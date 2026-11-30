# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 13 lecture notes: the question, history and core concepts of Generative '
             'Models; likelihood and autoregressive models, latent variables and VAEs, adversarial networks and diffusion; '
             'worked examples, overlaps and differences with neighboring courses.'),
    lead=('We type "a red house on top of a snowy mountain" into a text box, and a few seconds later a picture that has '
          'never existed appears on the screen. It is not a copy of any photograph; the model has learned how millions of '
          'images are distributed and has drawn a new sample from that distribution. Generative Models is the course about '
          'this idea: how do we express a data distribution, how do we train it, and how do we sample from it? These notes '
          'introduce the course and work through its three core ideas with small examples you can compute by hand.'),
    ciktilar=[
        ('Generative and discriminative', 'Separate "predict the label" problems from "generate the data" problems; '
                                          'explain likelihood and perplexity.'),
        ('Autoregressive model', 'Build a bigram model from a small text and compute the likelihood and perplexity of a '
                                 'sequence by hand.'),
        ('Latent variables and VAEs', 'Compute the KL divergence between Gaussians and draw a sample with the '
                                      'reparameterization trick.'),
        ('Adversarial networks and diffusion', 'Find the optimal discriminator and compute a noised sample in the forward '
                                               'process of diffusion.'),
        ('Place of the course', 'State what separates generative models from deep learning, probabilistic graphical '
                                'models, natural language processing and computer graphics.'),
    ],
    giris=[
        'A discriminative model learns the label given an input <span class="m">x</span>, that is, the conditional '
        'distribution <span class="m">p(y | x)</span>. A generative model learns the distribution of the data itself, '
        '<span class="m">p(x)</span>. A model that knows the distribution can do two things: say how probable an example '
        'is (likelihood) and draw new examples from it. The second is the main interest of the course.',
        'The difficulty is that data such as images or text is high-dimensional. A 64×64 color image has 12,288 numbers, '
        'and the joint distribution of these numbers cannot be written as a table. The four families of the course get '
        'around this in four different ways: splitting the distribution into conditional pieces (autoregressive models), '
        'generating from a low-dimensional hidden variable (VAEs), never computing the likelihood but pitting a generator '
        'against a discriminator (GANs), or learning to erase noise step by step (diffusion).',
        ('h3', 'Training and evaluating'),
        'Most generative models are trained to increase the likelihood of real data under the model. This is the same as '
        'reducing the KL divergence between the real distribution and the model distribution. Since the likelihood cannot '
        'be computed directly in every family, sample quality is measured separately: FID for images, perplexity for text, '
        'and human judgment for both. "It looks nice" is not enough; diversity and memorization are checked too.',
    ],
    cekirdek=[
        dict(baslik='Likelihood and autoregressive models', govde=[
            'The probability of a sequence splits into conditional pieces by the chain rule of probability: '
            '<span class="m">p(x<sub>1</sub>, …, x<sub>n</sub>) = p(x<sub>1</sub>) · p(x<sub>2</sub> | x<sub>1</sub>) '
            '· … · p(x<sub>n</sub> | x<sub>1</sub>, …, x<sub>n−1</sub>)</span>. Autoregressive models teach each '
            'conditional factor to a neural network (or, in the simplest case, to a table of counts). The GPT family is the '
            'large-scale form of this idea: it predicts each token from the ones before it, and when generating, it appends '
            'the chosen token to the input and draws the next.',
            ('tanim', 'Likelihood and perplexity', '<p>For training data, the <strong>log-likelihood</strong> is the sum '
             '<span class="m">Σ ln p(x<sub>t</sub> | previous tokens)</span>; training increases it. '
             '<strong>Perplexity</strong> is the exponential of the negative average log-likelihood per token: '
             '<span class="m">exp(−(1/N) Σ ln p)</span>. It reads as the number of equally likely options the model is '
             'torn between at each step, on average.</p>'),
            ('ornek', 'A bigram model from a three-sentence text', '<p>The training text is three sentences: '
             '"the cat slept", "the dog slept", "the cat ran". We put [S] at the start and [E] at the end of each '
             'sentence. In a bigram model each word depends only on the previous one: '
             '<span class="m">p(w | previous) = count(previous, w) / count(previous)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Counts.</strong> [S]→the 3 times. the→cat 2, the→dog 1. cat→slept 1, cat→ran 1. '
             'dog→slept 1. slept→[E] 2, ran→[E] 1.</li>'
             '<li><strong>Probabilities.</strong> <span class="m">p(the | [S]) = 1</span>; '
             '<span class="m">p(cat | the) = 2/3</span>; <span class="m">p(dog | the) = 1/3</span>; '
             '<span class="m">p(slept | cat) = p(ran | cat) = 1/2</span>; '
             '<span class="m">p(slept | dog) = 1</span>; <span class="m">p([E] | slept) = p([E] | ran) = 1</span>.</li>'
             '<li><strong>Likelihood of a sentence.</strong> "the cat slept": '
             '<span class="m">1 · 2/3 · 1/2 · 1 = 1/3</span>. "the dog slept": '
             '<span class="m">1 · 1/3 · 1 · 1 = 1/3</span>. All three sentences get 1/3; their product is 1/27.</li>'
             '<li><strong>Perplexity.</strong> The three sentences contain 12 predictions (per sentence: the, cat/dog, '
             'slept/ran, [E]). The average log-likelihood is <span class="m">3 · ln(1/3) / 12 ≈ −0.275</span>; perplexity '
             'is <span class="m">exp(0.275) = 3<sup>1/4</sup> ≈ 1.32</span>.</li>'
             '<li><strong>Sampling.</strong> We start from [S]; "the" comes. Then we choose at random between cat and dog '
             'with probabilities 2/3 and 1/3, and so on. We stop when [E] comes.</li></ol>'
             '<p>The model explains the training sentences with perplexity 1.32: at each step there is almost a single '
             'option. For an unseen sentence such as "the dog ran", however, <span class="m">p(ran | dog) = 0</span>, so the '
             'likelihood is zero and the perplexity infinite.</p>'),
            'This last observation shows the weak side of maximum likelihood estimation: a count table treats whatever it '
            'has not seen in training as impossible. In practice a small constant is added to the counts (smoothing), or '
            'the conditional probabilities are learned by a neural network; because the network shares information among '
            'similar contexts, it can give some probability to an unseen sentence. Large transformer-based language models '
            'are the far end of this road.',
            ('hata', '<p>Reading perplexity like accuracy. Perplexity is comparable only under the same vocabulary and the '
             'same tokenization: the perplexity of a model that predicts single letters cannot be compared directly with '
             'that of a model that predicts words. A model that gives equal probability to 6 words at every step has '
             'perplexity exactly 6; that is the baseline of random guessing.</p>'),
        ]),
        dict(baslik='Latent variables and the variational autoencoder', govde=[
            'We can assume that images live in a small region of the 12,288-dimensional space: faces vary, but they can be '
            'described with a few hundred free features (pose, lighting, age, and so on). We denote these features by a '
            '<em>latent variable</em> <span class="m">z</span>. Generation takes two steps: choose '
            '<span class="m">z ~ N(0, 1)</span>, then produce <span class="m">x</span> with a decoder network. In training, '
            'an <em>encoder</em> proposes, for a given <span class="m">x</span>, a distribution of plausible '
            '<span class="m">z</span> values, of the form <span class="m">N(μ, σ<sup>2</sup>)</span>.',
            ('tanim', 'The VAE loss', '<p>For one example the loss has two terms: the <strong>reconstruction error</strong> '
             '(how badly the decoder rebuilds <span class="m">x</span>) plus the <strong>KL term</strong>, the distance of '
             'the encoder\'s proposed distribution from the standard normal. For a one-dimensional Gaussian, '
             '<span class="m">KL(N(μ, σ<sup>2</sup>) ‖ N(0, 1)) = ½ (μ<sup>2</sup> + σ<sup>2</sup> − 1 − ln σ<sup>2</sup>)</span>. '
             'The negative of this sum is the ELBO (a lower bound on the log-likelihood).</p>'),
            'The KL term keeps the latent space regular, so that at generation time every '
            '<span class="m">z</span> drawn from <span class="m">N(0, 1)</span> lands in a region the decoder knows. '
            'During training, drawing <span class="m">z</span> would cut the gradient; the <strong>reparameterization '
            'trick</strong> fixes this: <span class="m">z = μ + σ · ε</span>, <span class="m">ε ~ N(0, 1)</span>. The '
            'randomness moves into <span class="m">ε</span>, and the gradient flows through <span class="m">μ</span> and '
            '<span class="m">σ</span>.',
            ('ornek', 'The VAE loss for one example', '<p>A one-dimensional toy model (the values are illustrative): the '
             'true value is <span class="m">x = 3</span>, the decoder is <span class="m">x̂ = 2z</span>, the reconstruction '
             'error is <span class="m">(x − x̂)<sup>2</sup></span>. Let us compare two encoders; the drawn noise is '
             '<span class="m">ε = 0.8</span> for both.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Encoder A:</strong> <span class="m">μ = 1, σ = 0.5</span>. '
             'KL = <span class="m">½ (1 + 0.25 − 1 − ln 0.25) = ½ (0.25 + 1.386) ≈ 0.818</span>.</li>'
             '<li><span class="m">z = 1 + 0.5 · 0.8 = 1.4</span>; <span class="m">x̂ = 2.8</span>; error '
             '<span class="m">(3 − 2.8)<sup>2</sup> = 0.04</span>. Loss ≈ <span class="m">0.04 + 0.818 = 0.858</span>.</li>'
             '<li><strong>Encoder B:</strong> <span class="m">μ = 0, σ = 1</span> (exactly the standard normal). '
             'KL = <span class="m">½ (0 + 1 − 1 − 0) = 0</span>.</li>'
             '<li><span class="m">z = 0 + 1 · 0.8 = 0.8</span>; <span class="m">x̂ = 1.6</span>; error '
             '<span class="m">(3 − 1.6)<sup>2</sup> = 1.96</span>. Loss = <span class="m">1.96 + 0 = 1.96</span>.</li></ol>'
             '<p>B is perfect as far as the KL is concerned, but because it proposes a fixed distribution without looking '
             'at the input, it cannot reconstruct the object. A adapts to the input and pays some KL in return. Training a '
             'VAE is finding the balance between these two terms. The loss falls from 1.96 to 0.86.</p>'),
            ('hata', '<p>Using the encoder at generation time. The encoder exists only to propose <span class="m">z</span> '
             'during training. When generating a new sample there is no input: <span class="m">z</span> is drawn directly '
             'from <span class="m">N(0, 1)</span> and given only to the decoder. The KL term is there precisely so that these '
             'drawn <span class="m">z</span> values resemble the codes the decoder has seen.</p>'),
        ]),
        dict(baslik='Adversarial networks and diffusion', govde=[
            'There are two other routes when the likelihood is hard to compute. In a <strong>GAN</strong>, a '
            '<em>generator</em> <span class="m">G</span> makes samples from noise and a <em>discriminator</em> '
            '<span class="m">D</span> guesses whether a sample is real or fake; the two play a zero-sum game. In '
            '<strong>diffusion</strong>, noise is added to the data step by step and a network learns to predict that '
            'noise; generation is the reverse of this process.',
            ('h3', 'GAN: the optimal discriminator'),
            'For a fixed generator, the best behavior of the discriminator is known in closed form. If at some point the '
            'real data probability is <span class="m">p</span> and the generator probability is <span class="m">q</span>, '
            'the optimal discriminator says <span class="m">D*(x) = p / (p + q)</span>. If the generator manages '
            '<span class="m">q = p</span>, then <span class="m">D* = ½</span> everywhere: the discriminator has to flip '
            'a coin.',
            ('ornek', 'A data distribution with two points', '<p>Let the data live only at points A and B '
             '(the values are illustrative): the real distribution is <span class="m">p = (0.8, 0.2)</span> and the '
             'generator is <span class="m">q = (0.4, 0.6)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Optimal discriminator.</strong> <span class="m">D*(A) = 0.8 / 1.2 ≈ 0.667</span>; '
             '<span class="m">D*(B) = 0.2 / 0.8 = 0.25</span>. It calls A real and B fake.</li>'
             '<li><strong>Value of the game</strong> <span class="m">V = E<sub>p</sub>[ln D] + E<sub>q</sub>[ln(1 − D)]'
             '</span> = <span class="m">0.8 ln(2/3) + 0.2 ln(1/4) + 0.4 ln(1/3) + 0.6 ln(3/4) ≈ −1.214</span>.</li>'
             '<li><strong>If the generator is perfect</strong> (<span class="m">q = p</span>) <span class="m">D* = ½</span> '
             'and <span class="m">V = ln ½ + ln ½ = −ln 4 ≈ −1.386</span>.</li></ol>'
             '<p>The difference, <span class="m">−1.214 − (−1.386) = 0.173</span>, measures the distance between the two '
             'distributions (twice the Jensen-Shannon divergence: 2 · 0.0863). The generator tries to reduce '
             '<span class="m">V</span>, that is, to drive this difference to zero against the best discriminator.</p>'),
            ('h3', 'Diffusion: adding noise and taking it back'),
            'In the forward process each step applies <span class="m">x<sub>t</sub> = √α<sub>t</sub> · x<sub>t−1</sub> + '
            '√(1 − α<sub>t</sub>) · ε<sub>t</sub></span>. Since a sum of Gaussians is Gaussian, all the steps can be '
            'written in one move: with <span class="m">ᾱ<sub>t</sub> = α<sub>1</sub> · … · α<sub>t</sub></span>, '
            '<span class="m">x<sub>t</sub> = √ᾱ<sub>t</sub> · x<sub>0</sub> + √(1 − ᾱ<sub>t</sub>) · ε</span>. For a '
            'given <span class="m">x<sub>t</sub></span>, the network predicts <span class="m">ε</span>; the loss is '
            '<span class="m">(ε − ε̂)<sup>2</sup></span>.',
            ('ornek', 'A three-step forward process', '<p>A one-dimensional data point '
             '<span class="m">x<sub>0</sub> = 2</span>; <span class="m">α = 0.9, 0.8, 0.7</span> '
             '(the values are illustrative).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Cumulative product.</strong> <span class="m">ᾱ<sub>1</sub> = 0.9</span>; '
             '<span class="m">ᾱ<sub>2</sub> = 0.9 · 0.8 = 0.72</span>; '
             '<span class="m">ᾱ<sub>3</sub> = 0.72 · 0.7 = 0.504</span>.</li>'
             '<li><strong>Coefficients (t = 3).</strong> Signal <span class="m">√0.504 ≈ 0.710</span>, noise '
             '<span class="m">√0.496 ≈ 0.704</span>. After three steps signal and noise carry almost equal weight.</li>'
             '<li><strong>One sample.</strong> For <span class="m">ε = 1</span>, '
             '<span class="m">x<sub>3</sub> = 0.710 · 2 + 0.704 · 1 ≈ 2.12</span>.</li>'
             '<li><strong>Reversing.</strong> Let the network predict <span class="m">ε̂ = 0.8</span>. '
             '<span class="m">x̂<sub>0</sub> = (x<sub>3</sub> − 0.704 · ε̂) / 0.710 ≈ (2.124 − 0.563) / 0.710 ≈ 2.20</span>; '
             'the loss is <span class="m">(1 − 0.8)<sup>2</sup> = 0.04</span>. A perfect prediction (ε̂ = 1) would give '
             '<span class="m">x̂<sub>0</sub> = 2</span>.</li></ol>'
             '<p>Real diffusion models use hundreds of steps; ᾱ<sub>t</sub> approaches zero and '
             '<span class="m">x<sub>T</sub></span> becomes pure noise. Generation starts from pure noise and removes the '
             'noise step by step using the network\'s predictions.</p>'),
            ('hata', '<p>Thinking of the GAN discriminator as a useful classifier once training ends. As the generator '
             'improves, <span class="m">D* → ½</span>; in the end the discriminator flips a coin. Its low accuracy is '
             'therefore not a bug but a sign that training is going well. The real problem is stability: the generator can '
             'get stuck producing only a few kinds of samples (mode collapse).</p>'),
        ]),
    ],
    ozet=[
        'A generative model learns the distribution of the data; likelihood says how probable an example is, and sampling '
        'produces new examples.',
        'Autoregressive models split the distribution into conditional pieces with the chain rule; the evaluation measure is '
        'perplexity, which equals <span class="m">V</span> for <span class="m">V</span> equally likely options.',
        'A VAE generates through a latent <span class="m">z</span>; the loss is reconstruction error plus a KL term, '
        '<span class="m">z</span> is drawn by reparameterization in training and from <span class="m">N(0, 1)</span> in '
        'generation.',
        'In a GAN the optimal discriminator is <span class="m">p / (p + q)</span>; if the generator matches the real '
        'distribution the discriminator stays at ½. Training stability and mode collapse are the main difficulties.',
        'Diffusion adds noise in the forward process and the network learns to predict it; the closed form '
        '<span class="m">x<sub>t</sub> = √ᾱ<sub>t</sub> x<sub>0</sub> + √(1 − ᾱ<sub>t</sub>) ε</span> makes training easy.',
    ],
    sorular=[
        ('In the bigram model built from the three-sentence text above, what is the likelihood of "the cat ran" (including '
         '[S] and [E])? What happens for "the dog ran"?',
         '<span class="m">p(the | [S]) · p(cat | the) · p(ran | cat) · p([E] | ran) = 1 · 2/3 · 1/2 · 1 = 1/3</span>. '
         'For "the dog ran", <span class="m">p(ran | dog) = 0</span>, so the product is zero: the model treats an unseen '
         'sentence as impossible; smoothing fixes this.'),
        ('A language model gives equal probability to 8 words at every step. What is its perplexity? Show the work with ln.',
         'At every step <span class="m">ln p = ln(1/8) = −2.079</span>; the average is the same. Perplexity is '
         '<span class="m">exp(2.079) = 8</span>. The model is as uncertain as if it chose among 8 options at each step.'),
        ('An encoder proposes <span class="m">μ = 2, σ = 1</span>. What is KL(N(μ, σ<sup>2</sup>) ‖ N(0, 1))? Do the same '
         'for <span class="m">μ = 0, σ<sup>2</sup> = 4</span>.',
         'First: <span class="m">½ (4 + 1 − 1 − ln 1) = ½ · 4 = 2</span>. Second: '
         '<span class="m">½ (0 + 4 − 1 − ln 4) = ½ (3 − 1.386) ≈ 0.807</span>. A mean far from 0 and a variance far from '
         '1 both increase the KL.'),
        ('In forward diffusion with two steps, <span class="m">α<sub>1</sub> = α<sub>2</sub> = 0.5</span>, '
         '<span class="m">x<sub>0</sub> = 4</span> and <span class="m">ε = −1</span>. What is '
         '<span class="m">x<sub>2</sub></span>?',
         '<span class="m">ᾱ<sub>2</sub> = 0.25</span>. The signal coefficient is <span class="m">√0.25 = 0.5</span> and the '
         'noise coefficient is <span class="m">√0.75 ≈ 0.866</span>. '
         '<span class="m">x<sub>2</sub> = 0.5 · 4 + 0.866 · (−1) ≈ 1.134</span>.'),
        ('At some point the real data probability is 0.3 and the generator probability is 0.1. What does the optimal '
         'discriminator say there? What if the generator reaches 0.3?',
         '<span class="m">D* = 0.3 / (0.3 + 0.1) = 0.75</span>: the point is probably real. If the generator reaches 0.3, '
         '<span class="m">D* = 0.3 / 0.6 = 0.5</span>: the discriminator can no longer tell them apart.'),
        ('We want to generate a new image from a trained VAE. Which steps are taken? Is the encoder used?',
         '<span class="m">z</span> is drawn directly from <span class="m">N(0, 1)</span> and given to the decoder; the '
         'encoder is not used because there is no input image. This works because the KL term kept the '
         '<span class="m">z</span> values drawn in training inside the region the decoder knows.'),
    ],
    ileri=[
        'D. Foster, <em>Generative Deep Learning</em> (2nd ed., 2023): builds VAEs, GANs, diffusion models and transformers '
        'from scratch in Keras code; shows the four families of these notes in practice.',
        'J. M. Tomczak, <em>Deep Generative Modeling</em> (2022): presents autoregressive models, flows, VAEs and GANs in a '
        'probabilistic framework, with the mathematics.',
        'I. Goodfellow, Y. Bengio and A. Courville, <em>Deep Learning</em> (2016): gives the theoretical background of '
        'generative models (likelihood, latent variables, sampling) at textbook level.',
    ],
)
