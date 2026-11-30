# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Guide to AI and Data Courses, Chapter 29 lecture notes: the question, history and core concepts of Time '
             'Series Analysis and Forecasting; trend and seasonality, stationarity and autocorrelation, exponential '
             'smoothing and forecast evaluation; worked examples, overlaps and differences with neighboring courses.'),
    lead=('A supermarket chain wants to know next week\'s milk sales. It has daily sales figures going back years, but '
          'these are not independent samples drawn at random; they are measurements that follow one another. Monday\'s '
          'sales depend on the weekend, and this summer resembles last summer. Time series analysis is the course about '
          'using that order: splitting a series into trend, season and noise, measuring how the past influences the '
          'future, and giving a forecast together with its uncertainty. These notes introduce the course and work '
          'through its three core ideas with small examples you can compute by hand.'),
    ciktilar=[
        ('Series components', 'Split a series into trend, seasonality and noise; carry out an additive decomposition '
                              'by hand on a small series.'),
        ('Differencing', 'Show by calculation which component the first difference and the seasonal difference remove.'),
        ('Autocorrelation', 'Compute the autocorrelation coefficient of a series and follow how the forecast of an '
                            'autoregressive (AR) model returns to the mean.'),
        ('Forecasting and validation', 'Produce forecasts with exponential smoothing, measure the error with a '
                                       'time-based validation and interpret a prediction interval.'),
        ('Place of the course', 'State what separates time series analysis from statistics, signal processing, '
                                'machine learning and deep learning.'),
    ],
    giris=[
        'In probability and statistics we usually assume that observations are independent of each other: the heights in '
        'a sample give the same result in whatever order they were drawn. In a time series this assumption collapses. '
        'The <em>order</em> of the measurements is itself information: yesterday\'s temperature says something about '
        'today\'s, and January\'s sales affect February\'s. The course treats this dependence not as a flaw but as a '
        'resource to be used for forecasting.',
        'Two consequences follow at once. First, we cannot split the data by shuffling: the model is always trained on '
        'the past and tested on the future. Second, a forecast is not a single number; uncertainty grows with the '
        'horizon, and a forecast given without it is incomplete. Three questions recur throughout the course: what is in '
        'the series (trend, season, noise)? How much does the past determine the future (autocorrelation)? How far can '
        'we trust the forecast (validation and intervals)?',
        ('h3', 'Four components'),
        'The classical view splits a series into four parts: the long-run direction, the <strong>trend</strong>; '
        'the <strong>seasonality</strong> that repeats at a fixed interval (week, month, year); longer, irregular '
        '<em>cycles</em> around the trend; and unexplained <strong>noise</strong>. If the parts add up, the model is '
        '<em>additive</em>; if the seasonal swing grows as the series grows, the parts multiply, and taking logarithms '
        'turns the product into a sum. The three core sections below build on this split.',
    ],
    cekirdek=[
        dict(baslik='Trend, seasonality and differencing', govde=[
            'The first step in understanding a series is to take it apart. In an <em>additive decomposition</em> we write '
            '<span class="m">y<sub>t</sub> = T<sub>t</sub> + S<sub>t</sub> + e<sub>t</sub></span>: trend, season and '
            'remainder. The trend is estimated by a <strong>moving average</strong> whose window is one season long; each '
            'window contains every phase of the season once, so the wave cancels out. The trend is then subtracted from '
            'the series and the remainders are averaged for each season: these are the <em>seasonal indices</em>.',
            ('tanim', 'Centered moving average', '<p>When the period is even (4 for quarterly data) the window mean falls '
             'between two observations. To fix this, the two ends get half weight: '
             '<span class="m">T<sub>t</sub> = (½y<sub>t−2</sub> + y<sub>t−1</sub> + y<sub>t</sub> + y<sub>t+1</sub> + '
             '½y<sub>t+2</sub>) / 4</span>.</p>'),
            ('ornek', 'Decomposing three years of quarterly data', '<p>Quarterly sales for three years (the values are '
             'illustrative): <span class="m">12, 18, 14, 8 | 16, 22, 18, 12 | 20, 26, 22, 16</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Trend.</strong> <span class="m">T<sub>3</sub> = (6 + 18 + 14 + 8 + 8)/4 = 13.5</span>; '
             '<span class="m">T<sub>4</sub> = (9 + 14 + 8 + 16 + 11)/4 = 14.5</span>. In the same way '
             '<span class="m">T<sub>3</sub>…T<sub>10</sub> = 13.5, 14.5, 15.5, 16.5, 17.5, 18.5, 19.5, 20.5</span>: '
             'the trend rises by 1 per quarter. Two values are missing at each end.</li>'
             '<li><strong>Detrended series.</strong> The values <span class="m">y − T</span> for '
             '<span class="m">t = 3…10</span> are <span class="m">0.5, −6.5, 0.5, 5.5, 0.5, −6.5, 0.5, 5.5</span>.</li>'
             '<li><strong>Seasonal indices.</strong> The two values of each quarter agree, so the averages are Q1 = 0.5, '
             'Q2 = 5.5, Q3 = 0.5, Q4 = −6.5. They sum to <span class="m">0.5 + 5.5 + 0.5 − 6.5 = 0</span>, so no further '
             'centering is needed. The fourth quarter lies 6.5 below the trend every year.</li>'
             '<li><strong>Forecast.</strong> If the trend continues at the same rate, <span class="m">T<sub>13</sub> = '
             '23.5</span> and <span class="m">T<sub>14</sub> = 24.5</span>. The first two quarters of year four: '
             '<span class="m">23.5 + 0.5 = 24</span> and <span class="m">24.5 + 5.5 = 30</span>.</li></ol>'
             '<p>The noise came out as exactly zero in this illustrative series; in real data the remainders are small '
             'but nonzero.</p>'),
            'Decomposition is for understanding the series. Before fitting a model we often need to make the series '
            '<strong>stationary</strong>, that is, to obtain a series whose mean does not drift over time. The shortest '
            'route is <em>differencing</em>: <span class="m">y′<sub>t</sub> = y<sub>t</sub> − y<sub>t−1</sub></span>. '
            'With seasonality we use the <em>seasonal difference</em>: <span class="m">y<sub>t</sub> − y<sub>t−4</sub>'
            '</span> (for quarterly data).',
            ('ornek', 'What does differencing remove?', '<p>Apply both differences to the series above.</p>'
             '<ul><li><strong>First difference</strong> (<span class="m">y<sub>t</sub> − y<sub>t−1</sub></span>): '
             '<span class="m">6, −4, −6, 8, 6, −4, −6, 8, 6, −4, −6</span>. The trend is gone, but the values still '
             'repeat every four steps; the season remains.</li>'
             '<li><strong>Seasonal difference</strong> (<span class="m">y<sub>t</sub> − y<sub>t−4</sub></span>): '
             '<span class="m">4, 4, 4, 4, 4, 4, 4, 4</span>. The season is gone; what is left is the constant 4, the '
             'yearly rise of the trend.</li></ul>'),
            ('hata', '<p>Believing the first difference also removes seasonality. In the example above the first '
             'difference carries the seasonal shape (6, −4, −6, 8) over unchanged. For a seasonal series, take the '
             'seasonal difference first; if a trend remains, apply the first difference after it. Differencing more '
             'than necessary is harmful too: it inflates the noise.</p>'),
        ]),
        dict(baslik='Stationarity, autocorrelation and autoregression', govde=[
            'A series is <strong>stationary</strong> if its mean, its variance and its relationship with its own past do '
            'not change over time. That is what lets a pattern learned in one period be assumed valid in another; '
            'classical models such as the ARIMA family are built on this assumption. A series with trend or seasonality '
            'is not stationary; differencing, logarithms and decomposition are used to bring a series closer to it.',
            'The structure of a stationary series is shown by its <strong>autocorrelation</strong>: the correlation of '
            'the series with a lagged copy of itself. For lag <span class="m">k</span> the autocorrelation coefficient '
            'is the sum of products of deviations from the mean divided by the sum of squared deviations.',
            ('tanim', 'Autocorrelation coefficient', '<p><span class="m">r<sub>k</sub> = Σ<sub>t=k+1…n</sub> '
             '(y<sub>t</sub> − ȳ)(y<sub>t−k</sub> − ȳ) / Σ<sub>t=1…n</sub> (y<sub>t</sub> − ȳ)<sup>2</sup></span>. '
             '<span class="m">r<sub>k</sub></span> lies between −1 and 1; its plot against the lag is called the ACF. '
             'If there is nothing but noise, the coefficients stay within roughly '
             '<span class="m">±2/√n</span>.</p>'),
            ('ornek', 'Autocorrelation of eight measurements', '<p>Series: <span class="m">3, 5, 4, 6, 8, 7, 9, 10</span> '
             '(<span class="m">n = 8</span>, the values are illustrative).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Mean.</strong> <span class="m">ȳ = 52/8 = 6.5</span>; the deviations are '
             '<span class="m">−3.5, −1.5, −2.5, −0.5, 1.5, 0.5, 2.5, 3.5</span>.</li>'
             '<li><strong>Denominator.</strong> The sum of squared deviations is '
             '<span class="m">12.25 + 2.25 + 6.25 + 0.25 + 2.25 + 0.25 + 6.25 + 12.25 = 42</span>.</li>'
             '<li><strong>Lag 1.</strong> The sum of products of neighboring deviations is '
             '<span class="m">20.25</span>; <span class="m">r<sub>1</sub> = 20.25/42 ≈ 0.48</span>.</li>'
             '<li><strong>Lag 2.</strong> The sum of products two steps apart is <span class="m">11</span>; '
             '<span class="m">r<sub>2</sub> = 11/42 ≈ 0.26</span>.</li>'
             '<li><strong>Interpretation.</strong> The band is <span class="m">±2/√8 ≈ ±0.71</span>. Both coefficients '
             'lie inside it: in so short a series we cannot tell the dependence from noise.</li></ol>'),
            'The simplest autocorrelated model is the <strong>first-order autoregression</strong>, AR(1): '
            '<span class="m">y<sub>t</sub> − μ = φ (y<sub>t−1</sub> − μ) + e<sub>t</sub></span>. Here '
            '<span class="m">μ</span> is the mean of the series and <span class="m">φ</span> is the share of the past '
            'carried into the present. If <span class="m">|φ| &lt; 1</span> the series is stationary and its ACF decays '
            'as <span class="m">φ<sup>k</sup></span>. For forecasting, the expected value of the noise is taken as 0, so '
            'the forecast <span class="m">h</span> steps ahead is <span class="m">μ + φ<sup>h</sup>(y<sub>n</sub> − μ)'
            '</span>.',
            ('ornek', 'An AR(1) forecast returns to the mean', '<p>Let <span class="m">μ = 50</span>, '
             '<span class="m">φ = 0.8</span> and the last observation <span class="m">y<sub>n</sub> = 60</span>, 10 '
             'above the mean.</p>'
             '<ol class="nt-steps">'
             '<li><span class="m">h = 1</span>: <span class="m">50 + 0.8 · 10 = 58</span>.</li>'
             '<li><span class="m">h = 2</span>: <span class="m">50 + 0.8<sup>2</sup> · 10 = 56.4</span>.</li>'
             '<li><span class="m">h = 3</span>: <span class="m">50 + 0.8<sup>3</sup> · 10 = 55.12</span>; '
             '<span class="m">h = 4</span>: <span class="m">54.096</span>.</li></ol>'
             '<p>The forecast approaches the mean at every step: the influence of the past melts away by repeated '
             'multiplication with <span class="m">φ</span>. If <span class="m">φ</span> is close to 1 the memory is long; '
             'if it is close to 0 the model forecasts nearly the mean. With <span class="m">φ = 1</span> the series is a '
             'random walk and not stationary; it must be differenced. The "I" (integrated) in ARIMA stands for exactly '
             'this differencing.</p>'),
            ('hata', '<p>Taking a single bar outside the band of an autocorrelation plot as proof of dependence. With a 95% '
             'band, even pure noise puts about one lag in twenty outside it. Look at the pattern rather than at single '
             'bars: are the first lags significant and decaying smoothly, or is there a spike at every seasonal '
             'lag?</p>'),
        ]),
        dict(baslik='Exponential smoothing and testing a forecast', govde=[
            'Whatever the structure of a model, what really sets a forecasting method apart is how much it errs when tested '
            'on new data. One of the simplest and, surprisingly, strongest methods is <strong>exponential '
            'smoothing</strong>: the forecast of the future is an average of past values with <em>exponentially '
            'decreasing weights</em>. The recent past counts more, the distant past less.',
            ('tanim', 'Simple exponential smoothing', '<p><span class="m">ℓ<sub>t</sub> = α y<sub>t</sub> + (1 − α) '
             'ℓ<sub>t−1</sub></span>, starting from <span class="m">ℓ<sub>1</sub> = y<sub>1</sub></span>. '
             '<span class="m">ℓ<sub>t</sub></span> is the level of the series; the forecast of the next value is '
             '<span class="m">ŷ<sub>t+1</sub> = ℓ<sub>t</sub></span>, and the same for later horizons. '
             '<span class="m">α</span> lies between 0 and 1: near 1 the forecast clings to the last observation, near 0 '
             'it drifts slowly.</p>'),
            ('ornek', 'Smoothing and one-step errors', '<p>Series: <span class="m">20, 24, 22, 26, 30, 28</span>, '
             '<span class="m">α = 0.5</span> (the values are illustrative).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Level.</strong> <span class="m">ℓ<sub>1</sub> = 20</span>; '
             '<span class="m">ℓ<sub>2</sub> = 0.5·24 + 0.5·20 = 22</span>; <span class="m">ℓ<sub>3</sub> = 22</span>; '
             '<span class="m">ℓ<sub>4</sub> = 24</span>; <span class="m">ℓ<sub>5</sub> = 27</span>; '
             '<span class="m">ℓ<sub>6</sub> = 27.5</span>.</li>'
             '<li><strong>One-step forecasts.</strong> For <span class="m">t = 2…6</span> the forecast is the previous '
             'level: <span class="m">20, 22, 22, 24, 27</span>. The actual values are '
             '<span class="m">24, 22, 26, 30, 28</span>; the errors are <span class="m">4, 0, 4, 6, 1</span>.</li>'
             '<li><strong>Mean absolute error.</strong> <span class="m">MAE = (4 + 0 + 4 + 6 + 1)/5 = 3.0</span>.</li>'
             '<li><strong>Comparison.</strong> The "naive" method (forecast = previous value) gives errors '
             '<span class="m">4, 2, 4, 4, 2</span> and <span class="m">MAE = 3.2</span>. Smoothing is slightly better; '
             'but five points are too few for a conclusion, and the difference may be chance.</li>'
             '<li><strong>The future.</strong> The forecast of the next value is <span class="m">27.5</span>. The mean of '
             'the squared errors is <span class="m">(16 + 0 + 16 + 36 + 1)/5 = 13.8</span> and its square root '
             '<span class="m">≈ 3.71</span>. If the errors are taken as roughly normal, the 95% prediction interval is '
             '<span class="m">27.5 ± 1.96 · 3.71 ≈ 27.5 ± 7.3</span>, that is <span class="m">[20.2, 34.8]</span>.</li>'
             '</ol>'
             '<p>The interval says what the single number does not: the forecast is 27.5, but values between 20 and 35 '
             'would not be surprising. Because it rests on only five errors, this interval is rough too.</p>'),
            ('h3', 'Time-based validation'),
            'In machine learning, shuffling examples and splitting them into training and test sets is routine. In a time '
            'series it is forbidden: the points of a randomly chosen test set fall between their neighbors in the '
            'training set, and the model predicts the past while knowing the future. The right way is <em>rolling-origin '
            'validation</em>: train on the first <span class="m">k</span> points, forecast the next one, record the '
            'error, move the window one step and repeat. The one-step errors above were computed exactly this way: every '
            'forecast used only the data before it.',
            'There is a choice of error measure too: MAE is plain and robust to outliers, root mean squared error (RMSE) '
            'penalizes large errors more. To compare across series, percentage errors or errors scaled by the naive '
            'method are used. Whichever is chosen, every new method is compared with the <em>naive or seasonal naive '
            'forecast</em>: a complicated model that cannot beat it is not needed.',
            ('hata', '<p>Doing operations such as scaling, or taking the mean of the whole series, before the split. The '
             'mean and standard deviation must be computed from the training part only; otherwise values from the test '
             'period leak into training and the success on the test is false.</p>'),
        ]),
    ],
    ozet=[
        'In a time series the order of observations is itself information; a series is split into trend, seasonality '
        'and noise, and the forecast carries that structure forward.',
        'The moving average gives the trend and the seasonal indices give the repeating wave; the first difference '
        'removes the trend, the seasonal difference removes the season.',
        'In a stationary series autocorrelation measures the influence of the past; an AR(1) forecast returns to the '
        'mean at rate <span class="m">φ<sup>h</sup></span>, and ARIMA adds differencing to this idea.',
        'Exponential smoothing gives exponentially decreasing weights to the past; it is simple but strong, and the bar '
        'every new method must clear.',
        'Testing respects time order (rolling-origin validation); forecasts come with a prediction interval and are '
        'compared with the naive forecast.',
    ],
    sorular=[
        ('A quarterly sales series has trend 44 and seasonal indices +5, +10, −3, −12 in order. What is the additive '
         'forecast for the third quarter? Why do the indices sum to 0?',
         '<span class="m">44 + (−3) = 41</span>. The indices describe the wave around the trend; the mean deviation '
         'must be zero, otherwise the difference belongs to the trend (here <span class="m">5 + 10 − 3 − 12 = 0</span>).'),
        ('Series <span class="m">5, 8, 12, 17, 23</span>. Find the first and second differences. What kind of trend '
         'is it?',
         'First difference <span class="m">3, 4, 5, 6</span>; second difference <span class="m">1, 1, 1</span>. Because '
         'the first difference grows linearly, the trend is quadratic; because the second difference is constant, '
         'differencing twice makes the series stationary.'),
        ('Series <span class="m">2, 4, 6, 8</span>. Compute the lag-1 autocorrelation coefficient.',
         '<span class="m">ȳ = 5</span>; deviations <span class="m">−3, −1, 1, 3</span>. Denominator '
         '<span class="m">9 + 1 + 1 + 9 = 20</span>. Numerator '
         '<span class="m">(−1)(−3) + (1)(−1) + (3)(1) = 3 − 1 + 3 = 5</span>. '
         '<span class="m">r<sub>1</sub> = 5/20 = 0.25</span>.'),
        ('In an AR(1) model <span class="m">μ = 10</span>, <span class="m">φ = 0.5</span> and the last observation is '
         '14. What are the forecasts for the next three values?',
         'The deviation is 4. <span class="m">h = 1</span>: <span class="m">10 + 0.5·4 = 12</span>; '
         '<span class="m">h = 2</span>: <span class="m">10 + 0.25·4 = 11</span>; '
         '<span class="m">h = 3</span>: <span class="m">10 + 0.125·4 = 10.5</span>. The forecast approaches the mean, 10.'),
        ('Simple exponential smoothing with <span class="m">α = 0.3</span> on the series <span class="m">10, 20, 10</span>. '
         'Find the level after the third observation and the forecast of the fourth value.',
         '<span class="m">ℓ<sub>1</sub> = 10</span>; <span class="m">ℓ<sub>2</sub> = 0.3·20 + 0.7·10 = 13</span>; '
         '<span class="m">ℓ<sub>3</sub> = 0.3·10 + 0.7·13 = 12.1</span>. The forecast is <span class="m">12.1</span>. '
         'The low <span class="m">α</span> reacted slowly to the jump of the two observations.'),
        ('An analyst splits a monthly sales series at random into 80% training and 20% test and finds a very low error. '
         'Why is it unreliable, and what is the right way?',
         'The test months fall between neighboring months in the training set; the model knows the values around them '
         '(information from the future leaks) and sees an optimistic error. The right way is a time-based split or '
         'rolling-origin validation: training always comes before the test. The result should also be compared with '
         'the naive or seasonal naive forecast.'),
    ],
    ileri=[
        'R. J. Hyndman and G. Athanasopoulos, <em>Forecasting: Principles and Practice</em> (3rd ed., 2021): decomposition, '
        'exponential smoothing, ARIMA and rolling-origin validation in a freely readable, practical presentation.',
        'G. E. P. Box, G. M. Jenkins, G. C. Reinsel and G. M. Ljung, <em>Time Series Analysis: Forecasting and Control</em> '
        '(5th ed., 2015): the source of the method for building ARIMA models.',
        'R. H. Shumway and D. S. Stoffer, <em>Time Series Analysis and Its Applications</em> (4th ed., 2017): '
        'autocorrelation, AR models, state space and spectral analysis at a more theoretical level.',
    ],
)
