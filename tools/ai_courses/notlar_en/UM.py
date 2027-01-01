# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 13 lecture notes, Generative Models: likelihood and autoregressive models, latent variables and VAEs, adversarial networks and diffusion.',
    lead=('Type "a red house on top of a snowy mountain" into a text box, and a few seconds later a picture that has '
          'never existed appears on the screen. It is not a copy of any photograph: the model has learned how millions '
          'of images are distributed and has drawn a fresh sample from that distribution. Generative Models is the '
          'course built around this idea. How do we describe a data distribution, how do we train a model of it, and '
          'how do we sample from it? These notes introduce the course and work through its three core ideas with small '
          'examples you can compute by hand.'),
    ciktilar=[
        ('Generative and discriminative', 'Distinguish problems that predict a label from problems that generate data, '
                                          'and explain likelihood and perplexity.'),
        ('Autoregressive model', 'Build a bigram model from a short text and compute the likelihood and perplexity of a '
                                 'sequence by hand.'),
        ('Latent variables and VAEs', 'Compute the KL divergence between Gaussians and draw a sample using the '
                                      'reparameterization trick.'),
        ('Adversarial networks and diffusion', 'Find the optimal discriminator, and compute a noisy sample in the forward '
                                               'process of diffusion.'),
        ('Where the course fits', 'Explain how generative models differ from deep learning, probabilistic graphical '
                                  'models, natural language processing and computer graphics.'),
    ],
    giris=[
        'A discriminative model learns the label for a given input <span class="m">x</span>, that is, the conditional '
        'distribution <span class="m">p(y | x)</span>. A generative model instead learns the distribution of the data '
        'itself, <span class="m">p(x)</span>. A model that knows this distribution can do two things: tell how probable '
        'an example is (its likelihood) and draw new examples. The second is what this course is mainly about.',
        'The difficulty is that data such as images and text is high-dimensional. A 64×64 color image consists of '
        '12,288 numbers, and the joint distribution of all of them cannot possibly be written down as a table. The '
        'course\'s four families get around this in four different ways: by breaking the distribution into conditional '
        'pieces (autoregressive models), by generating from a low-dimensional latent (unobserved) variable '
        '(variational autoencoders, VAEs), by never computing the likelihood at all and instead pitting a generator '
        'against a discriminator (generative adversarial networks, GANs), or by learning to remove '
        'noise one step at a time (diffusion).',
        ('h3', 'Training and evaluating'),
        'Most generative models are trained to make real data more likely under the model, which amounts to shrinking '
        'the KL divergence between the real distribution and the model\'s distribution. The KL divergence measures how '
        'different two distributions are and is zero when they are identical (see '
        '<a href="Chapter_34_Information_Theory.html">Information Theory</a>). Because not every family can '
        'compute the likelihood directly, sample quality is measured separately: FID for images (it compares the distributions of features extracted from generated and real images; '
        'lower is better), perplexity for text, '
        'and human judgment for both. "It looks nice" is not enough; diversity and memorization have to be checked as '
        'well.',
    ],
    cekirdek=[
        dict(baslik='Likelihood and autoregressive models', govde=[
            'By the chain rule of probability, the probability of a sequence breaks down into conditional pieces: '
            '<span class="m">p(x<sub>1</sub>, …, x<sub>n</sub>) = p(x<sub>1</sub>) · p(x<sub>2</sub> | x<sub>1</sub>) '
            '· … · p(x<sub>n</sub> | x<sub>1</sub>, …, x<sub>n−1</sub>)</span>. An autoregressive model has a neural '
            'network learn each conditional factor (or, in the simplest case, a table of counts). The GPT family is this '
            'idea on a large scale: it predicts each token (a word or part of a word) from the tokens before it, and during generation it appends '
            'the chosen token to the input and then draws the next one.',
            ('tanim', 'Likelihood and perplexity', '<p>For the training data, the <strong>log-likelihood</strong> is the '
             'sum <span class="m">Σ ln p(x<sub>t</sub> | previous tokens)</span>, and training pushes it up. '
             '<strong>Perplexity</strong> is the exponential of the negative average log-likelihood per token, '
             '<span class="m">exp(−(1/N) Σ ln p)</span>, where N is the number of tokens. It can be read as the number of equally likely options the model '
             'is, on average, choosing between at each step.</p>'),
            ('ornek', 'A bigram model from a three-sentence text', '<p>The training text consists of three sentences: '
             '"the cat slept", "the dog slept" and "the cat ran". We mark the start of each sentence with [S] and the end '
             'with [E]. In a bigram model each word depends only on the word before it: '
             '<span class="m">p(w | previous) = count(previous, w) / count(previous)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Counts.</strong> [S]→the 3 times. the→cat 2, the→dog 1. cat→slept 1, cat→ran 1. '
             'dog→slept 1. slept→[E] 2, ran→[E] 1.</li>'
             '<li><strong>Probabilities.</strong> <span class="m">p(the | [S]) = 1</span>; '
             '<span class="m">p(cat | the) = 2/3</span>; <span class="m">p(dog | the) = 1/3</span>; '
             '<span class="m">p(slept | cat) = p(ran | cat) = 1/2</span>; '
             '<span class="m">p(slept | dog) = 1</span>; <span class="m">p([E] | slept) = p([E] | ran) = 1</span>.</li>'
             '<li><strong>Likelihood of a sentence.</strong> For "the cat slept" it is '
             '<span class="m">1 · 2/3 · 1/2 · 1 = 1/3</span>, and for "the dog slept" '
             '<span class="m">1 · 1/3 · 1 · 1 = 1/3</span>. Each of the three sentences gets 1/3, so their product is '
             '1/27.</li>'
             '<li><strong>Perplexity.</strong> The three sentences involve 12 predictions (four per sentence: the, '
             'cat/dog, slept/ran, [E]). The average log-likelihood is <span class="m">3 · ln(1/3) / 12 ≈ −0.275</span>, so '
             'the perplexity is <span class="m">exp(0.275) = 3<sup>1/4</sup> ≈ 1.32</span>.</li>'
             '<li><strong>Sampling.</strong> Starting from [S], the next word is "the". Then we pick cat or dog at random '
             'with probabilities 2/3 and 1/3, and so on, stopping when [E] appears.</li></ol>'
             '<p>The model explains its training sentences with a perplexity of 1.32, meaning there is almost only one '
             'option at each step. For an unseen sentence such as "the dog ran", however, '
             '<span class="m">p(ran | dog) = 0</span>, so the likelihood is zero and the perplexity is infinite.</p>'),
            'This last point exposes the weakness of maximum likelihood estimation: a table of counts treats anything it '
            'did not see in training as impossible. In practice, either a small constant is added to the counts '
            '(smoothing) or the conditional probabilities are learned by a neural network. Because the network shares '
            'information across similar contexts, it can give an unseen sentence some probability. Large '
            'transformer-based language models lie at the far end of this road.',
            ('hata', '<p>Reading perplexity as if it were accuracy. Perplexities can be compared only when the vocabulary '
             'and the tokenization are the same: a model that predicts single letters cannot be compared directly with one '
             'that predicts words. A model that gives 6 words equal probability at every step has a perplexity of exactly '
             '6, which is the baseline for random guessing.</p>'),
        ]),
        dict(baslik='Latent variables and the variational autoencoder', govde=[
            'It is reasonable to assume that images occupy only a small region of the 12,288-dimensional space. Faces '
            'vary, but they can be described by a few hundred free features such as pose, lighting and age. We represent '
            'these features with a <em>latent variable</em> <span class="m">z</span>. Generation then takes two steps: '
            'choose <span class="m">z ~ N(0, 1)</span> (draw it from the normal distribution with mean 0 and variance 1), and produce <span class="m">x</span> from it with a <em>decoder</em> '
            'network. During training, an <em>encoder</em> proposes, for a given <span class="m">x</span>, a distribution '
            'over plausible values of <span class="m">z</span> of the form <span class="m">N(μ, σ<sup>2</sup>)</span>.',
            ('tanim', 'The VAE loss', '<p>For a single example the loss has two terms: the <strong>reconstruction '
             'error</strong>, which measures how poorly the decoder rebuilds <span class="m">x</span>, plus the '
             '<strong>KL term</strong>, which measures how far the encoder\'s proposed distribution is from the standard '
             'normal. For a one-dimensional Gaussian, '
             '<span class="m">KL(N(μ, σ<sup>2</sup>) ‖ N(0, 1)) = ½ (μ<sup>2</sup> + σ<sup>2</sup> − 1 − ln σ<sup>2</sup>)</span>. '
             'Up to a constant, the negative of this sum is the ELBO (evidence lower bound), a lower bound on the '
             'log-likelihood.</p>'),
            'The KL term keeps the latent space well organized, so that at generation time any '
            '<span class="m">z</span> drawn from <span class="m">N(0, 1)</span> falls in a region the decoder is familiar '
            'with. During training, sampling <span class="m">z</span> would block the gradient, and the '
            '<strong>reparameterization trick</strong> gets around this by writing <span class="m">z = μ + σ · ε</span> '
            'with <span class="m">ε ~ N(0, 1)</span>. The randomness is moved into <span class="m">ε</span>, and the '
            'gradient can flow through <span class="m">μ</span> and <span class="m">σ</span>.',
            ('ornek', 'The VAE loss for one example', '<p>Consider a one-dimensional toy model (the values are '
             'illustrative): the true value is <span class="m">x = 3</span>, the decoder is <span class="m">x̂ = 2z</span>, '
             'and the reconstruction error is <span class="m">(x − x̂)<sup>2</sup></span>. We compare two encoders, '
             'using the same noise draw <span class="m">ε = 0.8</span> for both.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Encoder A:</strong> <span class="m">μ = 1, σ = 0.5</span>. '
             'KL = <span class="m">½ (1 + 0.25 − 1 − ln 0.25) = ½ (0.25 + 1.386) ≈ 0.818</span>.</li>'
             '<li><span class="m">z = 1 + 0.5 · 0.8 = 1.4</span>, so <span class="m">x̂ = 2.8</span> and the error is '
             '<span class="m">(3 − 2.8)<sup>2</sup> = 0.04</span>. The loss is ≈ <span class="m">0.04 + 0.818 = 0.858</span>.</li>'
             '<li><strong>Encoder B:</strong> <span class="m">μ = 0, σ = 1</span>, exactly the standard normal. '
             'KL = <span class="m">½ (0 + 1 − 1 − 0) = 0</span>.</li>'
             '<li><span class="m">z = 0 + 1 · 0.8 = 0.8</span>, so <span class="m">x̂ = 1.6</span> and the error is '
             '<span class="m">(3 − 1.6)<sup>2</sup> = 1.96</span>. The loss is <span class="m">1.96 + 0 = 1.96</span>.</li></ol>'
             '<p>As far as the KL term goes, B is perfect, but since it proposes the same distribution without looking at '
             'the input, it cannot reconstruct the object. A adapts to the input and pays a little KL in return. Training '
             'a VAE means finding the balance between these two terms; here the loss falls from 1.96 to 0.86.</p>'),
            ('hata', '<p>Using the encoder at generation time. The encoder\'s only job is to propose '
             '<span class="m">z</span> during training. When generating a new sample there is no input at all: '
             '<span class="m">z</span> is drawn straight from <span class="m">N(0, 1)</span> and passed to the decoder '
             'alone. The KL term exists precisely so that these drawn values of <span class="m">z</span> resemble the '
             'codes the decoder saw in training.</p>'),
        ]),
        dict(baslik='Adversarial networks and diffusion', govde=[
            'When the likelihood is hard to compute, two other routes are available. In a <strong>GAN</strong>, a '
            '<em>generator</em> <span class="m">G</span> turns noise into samples while a <em>discriminator</em> '
            '<span class="m">D</span> tries to tell whether a sample is real or fake, and the two play a zero-sum game: one side\'s gain is the other\'s loss. '
            'In <strong>diffusion</strong>, noise is added to the data step by step, a network learns to predict that '
            'noise, and generation runs the process in reverse.',
            ('h3', 'GAN: the optimal discriminator'),
            'For a fixed generator, the discriminator\'s best strategy has a closed form. If at some point the real data '
            'has probability <span class="m">p</span> and the generator has probability <span class="m">q</span>, the '
            'optimal discriminator outputs <span class="m">D*(x) = p / (p + q)</span>. If the generator achieves '
            '<span class="m">q = p</span>, then <span class="m">D* = ½</span> everywhere, and the discriminator can do no '
            'better than flip a coin.',
            ('ornek', 'A data distribution with two points', '<p>Suppose the data can take only two values, A and B '
             '(the values are illustrative), with real distribution <span class="m">p = (0.8, 0.2)</span> and generator '
             'distribution <span class="m">q = (0.4, 0.6)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Optimal discriminator.</strong> <span class="m">D*(A) = 0.8 / 1.2 ≈ 0.667</span> and '
             '<span class="m">D*(B) = 0.2 / 0.8 = 0.25</span>, so it calls A real and B fake.</li>'
             '<li><strong>Value of the game.</strong> <span class="m">V = E<sub>p</sub>[ln D] + E<sub>q</sub>[ln(1 − D)]'
             '</span> = <span class="m">0.8 ln(2/3) + 0.2 ln(1/4) + 0.4 ln(1/3) + 0.6 ln(3/4) ≈ −1.214</span>, where <span class="m">E<sub>p</sub></span> is the expected '
             'value under p.</li>'
             '<li><strong>With a perfect generator</strong> (<span class="m">q = p</span>), <span class="m">D* = ½</span> '
             'and <span class="m">V = ln ½ + ln ½ = −ln 4 ≈ −1.386</span>.</li></ol>'
             '<p>The difference, <span class="m">−1.2137 − (−1.3863) ≈ 0.173</span>, measures how far apart the two '
             'distributions are (it is twice the Jensen-Shannon divergence: 2 · 0.0863). The generator tries to lower '
             '<span class="m">V</span>, which means driving this difference to zero against the best possible '
             'discriminator.</p>'),
            ('h3', 'Diffusion: adding noise and taking it back'),
            'Each step of the forward process applies <span class="m">x<sub>t</sub> = √α<sub>t</sub> · x<sub>t−1</sub> + '
            '√(1 − α<sub>t</sub>) · ε<sub>t</sub></span>. Since a sum of independent normal variables is again normal, all the steps can '
            'be combined into one: with <span class="m">ᾱ<sub>t</sub> = α<sub>1</sub> · … · α<sub>t</sub></span>, '
            '<span class="m">x<sub>t</sub> = √ᾱ<sub>t</sub> · x<sub>0</sub> + √(1 − ᾱ<sub>t</sub>) · ε</span>. Given '
            '<span class="m">x<sub>t</sub></span>, the network predicts <span class="m">ε</span>, and the loss is '
            '<span class="m">(ε − ε̂)<sup>2</sup></span>.',
            ('ornek', 'A three-step forward process', '<p>Take a one-dimensional data point '
             '<span class="m">x<sub>0</sub> = 2</span> and <span class="m">α = 0.9, 0.8, 0.7</span> '
             '(the values are illustrative).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Cumulative product.</strong> <span class="m">ᾱ<sub>1</sub> = 0.9</span>; '
             '<span class="m">ᾱ<sub>2</sub> = 0.9 · 0.8 = 0.72</span>; '
             '<span class="m">ᾱ<sub>3</sub> = 0.72 · 0.7 = 0.504</span>.</li>'
             '<li><strong>Coefficients (t = 3).</strong> The signal coefficient is <span class="m">√0.504 ≈ 0.710</span> '
             'and the noise coefficient <span class="m">√0.496 ≈ 0.704</span>, so after three steps signal and noise have '
             'almost equal weight.</li>'
             '<li><strong>One sample.</strong> With <span class="m">ε = 1</span>, '
             '<span class="m">x<sub>3</sub> = 0.710 · 2 + 0.704 · 1 ≈ 2.12</span>.</li>'
             '<li><strong>Reversing.</strong> Suppose the network predicts <span class="m">ε̂ = 0.8</span>. Then '
             '<span class="m">x̂<sub>0</sub> = (x<sub>3</sub> − 0.704 · ε̂) / 0.710 ≈ (2.124 − 0.563) / 0.710 ≈ 2.20</span>, '
             'and the loss is <span class="m">(1 − 0.8)<sup>2</sup> = 0.04</span>. A perfect prediction (ε̂ = 1) would give '
             '<span class="m">x̂<sub>0</sub> = 2</span>.</li></ol>'
             '<p>Real diffusion models use hundreds of steps, so ᾱ<sub>t</sub> approaches zero and '
             '<span class="m">x<sub>T</sub></span> becomes pure noise. Generation starts from pure noise and removes it '
             'step by step using the network\'s predictions.</p>'),
            ('hata', '<p>Expecting the GAN discriminator to be a useful classifier once training is over. As the generator '
             'improves, <span class="m">D* → ½</span>, and in the end the discriminator is just flipping a coin. Its low '
             'accuracy is therefore not in itself a bug and can be a sign that training is going well. The real problem is stability: the '
             'generator can get stuck producing only a few kinds of sample (mode collapse).</p>'),
        ]),
    ],
    ozet=[
        'A generative model learns the distribution of the data: the likelihood says how probable an example is, and '
        'sampling produces new examples.',
        'Autoregressive models use the chain rule to break the distribution into conditional pieces. They are evaluated '
        'by perplexity, which equals <span class="m">k</span> when there are <span class="m">k</span> equally likely '
        'options.',
        'A VAE generates through a latent variable <span class="m">z</span>. Its loss is the reconstruction error plus a '
        'KL term, and <span class="m">z</span> is obtained by reparameterization during training and drawn from '
        '<span class="m">N(0, 1)</span> during generation.',
        'In a GAN the optimal discriminator is <span class="m">p / (p + q)</span>, and once the generator matches the '
        'real distribution the discriminator stays at ½. Training stability and mode collapse are the main '
        'difficulties.',
        'Diffusion adds noise in the forward process, and the network learns to predict that noise. The closed form '
        '<span class="m">x<sub>t</sub> = √ᾱ<sub>t</sub> x<sub>0</sub> + √(1 − ᾱ<sub>t</sub>) ε</span> makes training '
        'straightforward.',
    ],
    sorular=[
        ('In the bigram model built from the three-sentence text above, what is the likelihood of "the cat ran" '
         '(including [S] and [E])? What happens with "the dog ran"?',
         '<span class="m">p(the | [S]) · p(cat | the) · p(ran | cat) · p([E] | ran) = 1 · 2/3 · 1/2 · 1 = 1/3</span>. '
         'For "the dog ran", <span class="m">p(ran | dog) = 0</span>, so the product is zero: the model treats a sentence '
         'it has never seen as impossible. Smoothing solves this.'),
        ('A language model gives 8 words equal probability at every step. What is its perplexity? Show the calculation '
         'using ln.',
         'At every step <span class="m">ln p = ln(1/8) = −2.079</span>, so the average is the same. The perplexity is '
         '<span class="m">exp(2.079) = 8</span>: the model is as uncertain as if it were choosing among 8 options at each '
         'step.'),
        ('An encoder proposes <span class="m">μ = 2, σ = 1</span>. What is KL(N(μ, σ<sup>2</sup>) ‖ N(0, 1))? Repeat the '
         'calculation for <span class="m">μ = 0, σ<sup>2</sup> = 4</span>.',
         'The first is <span class="m">½ (4 + 1 − 1 − ln 1) = ½ · 4 = 2</span>, and the second '
         '<span class="m">½ (0 + 4 − 1 − ln 4) = ½ (3 − 1.386) ≈ 0.807</span>. Both a mean far from 0 and a variance '
         'far from 1 increase the KL.'),
        ('In a two-step forward diffusion, <span class="m">α<sub>1</sub> = α<sub>2</sub> = 0.5</span>, '
         '<span class="m">x<sub>0</sub> = 4</span> and <span class="m">ε = −1</span>. What is '
         '<span class="m">x<sub>2</sub></span>?',
         '<span class="m">ᾱ<sub>2</sub> = 0.25</span>, so the signal coefficient is <span class="m">√0.25 = 0.5</span> and '
         'the noise coefficient <span class="m">√0.75 ≈ 0.866</span>. Therefore '
         '<span class="m">x<sub>2</sub> = 0.5 · 4 + 0.866 · (−1) ≈ 1.134</span>.'),
        ('At a certain point the real data has probability 0.3 and the generator probability 0.1. What does the optimal '
         'discriminator output there? What if the generator rises to 0.3?',
         '<span class="m">D* = 0.3 / (0.3 + 0.1) = 0.75</span>, so the point is probably real. If the generator rises to '
         '0.3, <span class="m">D* = 0.3 / 0.6 = 0.5</span>, and the discriminator can no longer tell the two apart.'),
        ('We want to generate a new image from a trained VAE. What are the steps? Is the encoder involved?',
         '<span class="m">z</span> is drawn directly from <span class="m">N(0, 1)</span> and passed to the decoder. The '
         'encoder is not used, since there is no input image. This works because the KL term kept the values of '
         '<span class="m">z</span> seen in training inside the region the decoder knows.'),
    ],
    ileri=[
        'D. Foster, <em>Generative Deep Learning</em> (2nd ed., 2023): builds VAEs, GANs, diffusion models and '
        'transformers from scratch in Keras, showing the four families covered in these notes in practice.',
        'J. M. Tomczak, <em>Deep Generative Modeling</em> (2022): presents autoregressive models, flows, VAEs and GANs '
        'within a probabilistic framework, mathematics included.',
        'I. Goodfellow, Y. Bengio and A. Courville, <em>Deep Learning</em> (2016): provides the theoretical background '
        'for generative models (likelihood, latent variables, sampling) at textbook level.',
    ],
)
