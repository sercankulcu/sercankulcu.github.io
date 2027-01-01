# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Chapter 29 lecture notes, Time Series Analysis and Forecasting: trend and seasonality, autocorrelation, exponential smoothing and testing forecasts.',
    lead=('A supermarket chain wants to know next week\'s milk sales. It has daily sales figures going back years, but '
          'they are not independent samples drawn at random; they are measurements taken one after another. Monday\'s '
          'sales depend on the weekend, and this summer looks like last summer. Time series analysis is the course about '
          'exploiting that order: breaking a series down into trend, season and noise, measuring how strongly the past shapes the '
          'future, and producing a forecast together with its uncertainty. These notes introduce the course and work '
          'through its three core ideas with small examples you can compute by hand.'),
    ciktilar=[
        ('Series components', 'Break a series down into trend, seasonality and noise, and carry out an additive decomposition '
                              'of a small series by hand.'),
        ('Differencing', 'Show by calculation which component the first difference and the seasonal difference each remove.'),
        ('Autocorrelation', 'Compute the autocorrelation coefficient of a series, and follow how the forecast of an '
                            'autoregressive (AR) model returns to the mean.'),
        ('Forecasting and validation', 'Produce forecasts with exponential smoothing, measure their error with '
                                       'time-based validation, and interpret a prediction interval.'),
        ('Where the course fits', 'Explain what distinguishes time series analysis from statistics, signal processing, '
                                'machine learning and deep learning.'),
    ],
    giris=[
        'Probability and statistics usually assume that observations are independent of one another: the heights in '
        'a sample give the same result whatever order they were drawn in. In a time series this assumption breaks down. '
        'The <em>order</em> of the measurements is itself information: yesterday\'s temperature tells us something about '
        'today\'s, and January\'s sales affect February\'s. The course treats this dependence not as a nuisance but as a '
        'resource to exploit for forecasting.',
        'Two consequences follow immediately. First, the data cannot be split by shuffling; a model is always trained on '
        'the past and tested on the future. Second, a forecast is not a single number. Uncertainty grows with the '
        'horizon, and a forecast that does not state it is incomplete. Three questions run through the whole course. What is in '
        'the series (trend, season, noise)? How far does the past determine the future (autocorrelation)? And how much can '
        'we trust the forecast (validation and intervals)?',
        ('h3', 'Four components'),
        'The classical view splits a series into four parts: the long-run direction, or <strong>trend</strong>; '
        '<strong>seasonality</strong>, which repeats at a fixed interval (week, month, year); longer, irregular '
        '<em>cycles</em> around the trend; and unexplained <strong>noise</strong>. If the parts add up, the model is '
        '<em>additive</em>. If the seasonal swings grow as the series grows, the parts multiply instead, and taking logarithms '
        'turns the product into a sum. The three core sections below build on this decomposition.',
    ],
    cekirdek=[
        dict(baslik='Trend, seasonality and differencing', govde=[
            'The first step in understanding a series is to take it apart. An <em>additive decomposition</em> writes '
            '<span class="m">y<sub>t</sub> = T<sub>t</sub> + S<sub>t</sub> + e<sub>t</sub></span>: trend, season and '
            'remainder. The trend is estimated with a <strong>moving average</strong> whose window spans exactly one season. Since each '
            'window contains every phase of the season once, the seasonal wave cancels out. The trend is then subtracted from '
            'the series, and the remainders are averaged for each season to give the <em>seasonal indices</em>.',
            ('tanim', 'Centered moving average', '<p>When the period is even (4 for quarterly data), the window mean falls '
             'between two observations. The fix is to give the two end values half weight: '
             '<span class="m">T<sub>t</sub> = (½y<sub>t−2</sub> + y<sub>t−1</sub> + y<sub>t</sub> + y<sub>t+1</sub> + '
             '½y<sub>t+2</sub>) / 4</span>.</p>'),
            ('ornek', 'Decomposing three years of quarterly data', '<p>The quarterly sales for three years are (the values are '
             'illustrative) <span class="m">12, 18, 14, 8 | 16, 22, 18, 12 | 20, 26, 22, 16</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Trend.</strong> <span class="m">T<sub>3</sub> = (6 + 18 + 14 + 8 + 8)/4 = 13.5</span> and '
             '<span class="m">T<sub>4</sub> = (9 + 14 + 8 + 16 + 11)/4 = 14.5</span>. Continuing in the same way gives '
             '<span class="m">T<sub>3</sub>…T<sub>10</sub> = 13.5, 14.5, 15.5, 16.5, 17.5, 18.5, 19.5, 20.5</span>, so '
             'the trend rises by 1 each quarter. Two values are lost at each end.</li>'
             '<li><strong>Detrended series.</strong> The values of <span class="m">y − T</span> for '
             '<span class="m">t = 3…10</span> are <span class="m">0.5, −6.5, 0.5, 5.5, 0.5, −6.5, 0.5, 5.5</span>.</li>'
             '<li><strong>Seasonal indices.</strong> The two values for each quarter agree, so the averages are Q1 = 0.5, '
             'Q2 = 5.5, Q3 = 0.5 and Q4 = −6.5. They add up to <span class="m">0.5 + 5.5 + 0.5 − 6.5 = 0</span>, so no further '
             'centering is needed. Every year, the fourth quarter sits 6.5 below the trend.</li>'
             '<li><strong>Forecast.</strong> If the trend keeps rising at the same rate, <span class="m">T<sub>13</sub> = '
             '23.5</span> and <span class="m">T<sub>14</sub> = 24.5</span>, so the first two quarters of year four are forecast as '
             '<span class="m">23.5 + 0.5 = 24</span> and <span class="m">24.5 + 5.5 = 30</span>.</li></ol>'
             '<p>In this illustrative series the noise comes out exactly zero; in real data the remainders are small '
             'but not zero.</p>'),
            'Decomposition helps us understand a series. Before fitting a model, however, we often need to make the series '
            '<strong>stationary</strong>, that is, to turn it into a series whose mean does not drift over time. The quickest '
            'way is <em>differencing</em>: <span class="m">y′<sub>t</sub> = y<sub>t</sub> − y<sub>t−1</sub></span>. '
            'When there is seasonality, we use the <em>seasonal difference</em> <span class="m">y<sub>t</sub> − y<sub>t−4</sub>'
            '</span> (for quarterly data).',
            ('ornek', 'What does differencing remove?', '<p>Let us apply both kinds of difference to the series above.</p>'
             '<ul><li><strong>First difference</strong> (<span class="m">y<sub>t</sub> − y<sub>t−1</sub></span>): '
             '<span class="m">6, −4, −6, 8, 6, −4, −6, 8, 6, −4, −6</span>. The trend has gone, but the values still '
             'repeat every four steps, so the season remains.</li>'
             '<li><strong>Seasonal difference</strong> (<span class="m">y<sub>t</sub> − y<sub>t−4</sub></span>): '
             '<span class="m">4, 4, 4, 4, 4, 4, 4, 4</span>. The season has gone, and all that is left is the constant 4, the '
             'yearly rise of the trend.</li></ul>'),
            ('hata', '<p>Assuming that the first difference also removes seasonality. In the example above, the first '
             'difference carries the seasonal pattern (6, −4, −6, 8) through unchanged. For a seasonal series, take the '
             'seasonal difference first, and if a trend remains, apply the first difference afterwards. Differencing more '
             'than necessary does harm as well, because it amplifies the noise.</p>'),
        ]),
        dict(baslik='Stationarity, autocorrelation and autoregression', govde=[
            'A series is <strong>stationary</strong> if its mean, its variance and its relationship with its own past do '
            'not change over time. Only then can a pattern learned in one period be assumed to hold in another, and '
            'classical models such as the ARIMA family are built on this assumption. A series with a trend or seasonality '
            'is not stationary; differencing, logarithms and decomposition are the tools for bringing it closer to stationarity.',
            'The structure of a stationary series is revealed by its <strong>autocorrelation</strong>, the correlation between '
            'the series and a lagged copy of itself. For lag <span class="m">k</span>, the autocorrelation coefficient '
            'is the sum of the products of deviations from the mean, divided by the sum of the squared deviations.',
            ('tanim', 'Autocorrelation coefficient', '<p><span class="m">r<sub>k</sub> = Σ<sub>t=k+1…n</sub> '
             '(y<sub>t</sub> − ȳ)(y<sub>t−k</sub> − ȳ) / Σ<sub>t=1…n</sub> (y<sub>t</sub> − ȳ)<sup>2</sup></span>. '
             '<span class="m">r<sub>k</sub></span> lies between −1 and 1, and its plot against the lag is called the ACF '
             '(autocorrelation function). If the series is pure noise, about 95% of the coefficients stay within '
             '<span class="m">±2/√n</span>.</p>'),
            ('ornek', 'Autocorrelation of eight measurements', '<p>The series is <span class="m">3, 5, 4, 6, 8, 7, 9, 10</span> '
             '(<span class="m">n = 8</span>; the values are illustrative).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Mean.</strong> <span class="m">ȳ = 52/8 = 6.5</span>, and the deviations are '
             '<span class="m">−3.5, −1.5, −2.5, −0.5, 1.5, 0.5, 2.5, 3.5</span>.</li>'
             '<li><strong>Denominator.</strong> The sum of the squared deviations is '
             '<span class="m">12.25 + 2.25 + 6.25 + 0.25 + 2.25 + 0.25 + 6.25 + 12.25 = 42</span>.</li>'
             '<li><strong>Lag 1.</strong> The products of neighboring deviations add up to '
             '<span class="m">20.25</span>, so <span class="m">r<sub>1</sub> = 20.25/42 ≈ 0.48</span>.</li>'
             '<li><strong>Lag 2.</strong> The products of deviations two steps apart add up to <span class="m">11</span>, so '
             '<span class="m">r<sub>2</sub> = 11/42 ≈ 0.26</span>.</li>'
             '<li><strong>Interpretation.</strong> The noise band is <span class="m">±2/√8 ≈ ±0.71</span>. Both coefficients '
             'fall inside it, so in a series this short we cannot distinguish the dependence from noise. The series also '
             'rises steadily; in a real analysis we would difference it before looking at the autocorrelation. Here the '
             'aim is only to show the calculation.</li></ol>'),
            'The simplest autocorrelated model is the <strong>first-order autoregression</strong>, AR(1): '
            '<span class="m">y<sub>t</sub> − μ = φ (y<sub>t−1</sub> − μ) + e<sub>t</sub></span>. Here '
            '<span class="m">μ</span> is the mean of the series and <span class="m">φ</span> is the fraction of the past '
            'carried over into the present. If <span class="m">|φ| &lt; 1</span>, the series is stationary and its ACF decays '
            'like <span class="m">φ<sup>k</sup></span>. When forecasting, the noise is replaced by its expected value of 0, so '
            'the forecast <span class="m">h</span> steps ahead is <span class="m">μ + φ<sup>h</sup>(y<sub>n</sub> − μ)'
            '</span>.',
            ('ornek', 'An AR(1) forecast returns to the mean', '<p>Let <span class="m">μ = 50</span> and '
             '<span class="m">φ = 0.8</span>, and suppose the last observation is <span class="m">y<sub>n</sub> = 60</span>, 10 '
             'above the mean.</p>'
             '<ol class="nt-steps">'
             '<li><span class="m">h = 1</span>: <span class="m">50 + 0.8 · 10 = 58</span>.</li>'
             '<li><span class="m">h = 2</span>: <span class="m">50 + 0.8<sup>2</sup> · 10 = 56.4</span>.</li>'
             '<li><span class="m">h = 3</span>: <span class="m">50 + 0.8<sup>3</sup> · 10 = 55.12</span>; '
             '<span class="m">h = 4</span>: <span class="m">54.096</span>.</li></ol>'
             '<p>With every step the forecast moves closer to the mean, as the influence of the past fades through repeated '
             'multiplication by <span class="m">φ</span>. If <span class="m">φ</span> is close to 1, the memory is long; '
             'if it is close to 0, the model forecasts little more than the mean. With <span class="m">φ = 1</span>, the series is a '
             'random walk (each value is the previous one plus a random step). It is not stationary, so it has to be '
             'differenced.</p>'),
            'The name <strong>ARIMA</strong> (autoregressive integrated moving average) has three parts. AR is the '
            'autoregression above, "I" (integrated) stands for differencing, and MA means that the model includes a weighted sum '
            'of past forecast <em>errors</em>. This "moving average" is not the one used to find the trend in the previous '
            'section.',
            ('hata', '<p>Treating a single bar outside the band in an autocorrelation plot as proof of dependence. With a 95% '
             'band, even pure noise puts about one lag in twenty outside it. Look at the overall pattern rather than at individual '
             'bars: are the first few lags significant and decaying smoothly, or is there a spike at every seasonal '
             'lag?</p>'),
        ]),
        dict(baslik='Exponential smoothing and testing a forecast', govde=[
            'However a model is built, what really distinguishes one forecasting method from another is how large its errors are when it is tested '
            'on new data. One of the simplest methods, and surprisingly one of the strongest, is <strong>exponential '
            'smoothing</strong>: the forecast is an average of past values with <em>exponentially '
            'decreasing weights</em>, so the recent past counts for more and the distant past for less.',
            ('tanim', 'Simple exponential smoothing', '<p><span class="m">ℓ<sub>t</sub> = α y<sub>t</sub> + (1 − α) '
             'ℓ<sub>t−1</sub></span>, starting from <span class="m">ℓ<sub>1</sub> = y<sub>1</sub></span>. '
             '<span class="m">ℓ<sub>t</sub></span> is the level of the series, and the forecast of the next value is '
             '<span class="m">ŷ<sub>t+1</sub> = ℓ<sub>t</sub></span>; the same value serves for longer horizons. '
             '<span class="m">α</span> lies between 0 and 1. Close to 1, the forecast sticks to the latest observation; close to 0, '
             'it adjusts only slowly. This simple form follows neither trend nor seasonality; the version that adds both is '
             'called the Holt-Winters method.</p>'),
            ('ornek', 'Smoothing and one-step errors', '<p>The series is <span class="m">20, 24, 22, 26, 30, 28</span>, with '
             '<span class="m">α = 0.5</span> (the values are illustrative).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Level.</strong> <span class="m">ℓ<sub>1</sub> = 20</span>, '
             '<span class="m">ℓ<sub>2</sub> = 0.5·24 + 0.5·20 = 22</span>, <span class="m">ℓ<sub>3</sub> = 22</span>, '
             '<span class="m">ℓ<sub>4</sub> = 24</span>, <span class="m">ℓ<sub>5</sub> = 27</span> and '
             '<span class="m">ℓ<sub>6</sub> = 27.5</span>.</li>'
             '<li><strong>One-step forecasts.</strong> For <span class="m">t = 2…6</span>, each forecast is the previous '
             'level: <span class="m">20, 22, 22, 24, 27</span>. The actual values are '
             '<span class="m">24, 22, 26, 30, 28</span>, so the absolute errors are <span class="m">4, 0, 4, 6, 1</span>.</li>'
             '<li><strong>Mean absolute error.</strong> <span class="m">MAE = (4 + 0 + 4 + 6 + 1)/5 = 3.0</span>.</li>'
             '<li><strong>Comparison.</strong> The "naive" method (forecast = previous value) gives absolute errors of '
             '<span class="m">4, 2, 4, 4, 2</span> and <span class="m">MAE = 3.2</span>. Smoothing does slightly better, '
             'but five points are too few to draw a conclusion, and the difference may be due to chance.</li>'
             '<li><strong>The future.</strong> The forecast for the next value is <span class="m">27.5</span>. The mean of '
             'the squared errors is <span class="m">(16 + 0 + 16 + 36 + 1)/5 = 13.8</span>, and its square root is '
             '<span class="m">≈ 3.71</span>. If the errors are treated as roughly normal, the 95% prediction interval is '
             '<span class="m">27.5 ± 1.96 · 3.71 ≈ 27.5 ± 7.3</span>, that is, <span class="m">[20.2, 34.8]</span>.</li>'
             '</ol>'
             '<p>The interval says what the single number cannot: the forecast is 27.5, but any value between 20 and 35 '
             'would not be surprising. Since it rests on only five errors, the interval itself is only approximate.</p>'),
            ('h3', 'Time-based validation'),
            'In machine learning it is routine to shuffle the examples and split them into training and test sets. With a time '
            'series this is not allowed: the points of a randomly chosen test set sit between their neighbors in the '
            'training set, so the model ends up predicting the past while already knowing the future. The correct approach is <em>rolling-origin '
            'validation</em>: train on the first <span class="m">k</span> points, forecast the next one, record the '
            'error, move the window forward one step and repeat. The one-step errors above were computed in exactly this way, with every '
            'forecast using only the data that came before it.',
            'The error measure also has to be chosen. MAE is simple and robust to outliers, while the root mean squared error (RMSE) '
            'penalizes large errors more heavily. To compare across different series, percentage errors or errors scaled by those of the naive '
            'method are used. Whatever the measure, every new method should be compared with the <em>naive or seasonal naive '
            'forecast</em>; a complicated model that cannot beat it is not worth having.',
            ('hata', '<p>Performing operations such as scaling, or computing the mean of the whole series, before splitting the data. The '
             'mean and standard deviation must be computed from the training portion alone; otherwise information from the test '
             'period leaks into training, and the apparent success on the test set is an illusion.</p>'),
        ]),
    ],
    ozet=[
        'In a time series, the order of the observations is itself information. A series is broken down into trend, seasonality '
        'and noise, and the forecast carries that structure forward.',
        'The moving average gives the trend and the seasonal indices give the repeating wave. The first difference '
        'removes the trend, and the seasonal difference removes the season.',
        'In a stationary series, autocorrelation measures the influence of the past. An AR(1) forecast returns to the '
        'mean at the rate <span class="m">φ<sup>h</sup></span>, and ARIMA adds differencing to this idea.',
        'Exponential smoothing gives the past exponentially decreasing weights. It is simple but strong. Any new method '
        'should first beat the naive forecast.',
        'Testing respects the order of time (rolling-origin validation); forecasts come with a prediction interval and are '
        'compared with the naive forecast.',
    ],
    sorular=[
        ('A quarterly sales series has a trend value of 44 and seasonal indices of +5, +10, −3 and −12, in that order. What is the additive '
         'forecast for the third quarter? Why do the indices add up to 0?',
         '<span class="m">44 + (−3) = 41</span>. The indices describe the wave around the trend, so their average deviation '
         'must be zero; any nonzero average would really belong to the trend (here <span class="m">5 + 10 − 3 − 12 = 0</span>).'),
        ('For the series <span class="m">5, 8, 12, 17, 23</span>, find the first and second differences. What kind of trend '
         'does the series have?',
         'The first difference is <span class="m">3, 4, 5, 6</span> and the second difference is <span class="m">1, 1, 1</span>. Since '
         'the first difference grows linearly, the trend is quadratic; since the second difference is constant, '
         'differencing twice makes the series stationary.'),
        ('Compute the lag-1 autocorrelation coefficient of the series <span class="m">2, 4, 6, 8</span>.',
         '<span class="m">ȳ = 5</span>, and the deviations are <span class="m">−3, −1, 1, 3</span>. The denominator is '
         '<span class="m">9 + 1 + 1 + 9 = 20</span> and the numerator is '
         '<span class="m">(−1)(−3) + (1)(−1) + (3)(1) = 3 − 1 + 3 = 5</span>, so '
         '<span class="m">r<sub>1</sub> = 5/20 = 0.25</span>.'),
        ('In an AR(1) model, <span class="m">μ = 10</span>, <span class="m">φ = 0.5</span> and the last observation is '
         '14. What are the forecasts for the next three values?',
         'The deviation from the mean is 4. For <span class="m">h = 1</span>: <span class="m">10 + 0.5·4 = 12</span>; '
         'for <span class="m">h = 2</span>: <span class="m">10 + 0.25·4 = 11</span>; '
         'for <span class="m">h = 3</span>: <span class="m">10 + 0.125·4 = 10.5</span>. The forecasts approach the mean of 10.'),
        ('Apply simple exponential smoothing with <span class="m">α = 0.3</span> to the series <span class="m">10, 20, 10</span>. '
         'Find the level after the third observation and the forecast for the fourth value.',
         '<span class="m">ℓ<sub>1</sub> = 10</span>, <span class="m">ℓ<sub>2</sub> = 0.3·20 + 0.7·10 = 13</span> and '
         '<span class="m">ℓ<sub>3</sub> = 0.3·10 + 0.7·13 = 12.1</span>, so the forecast is <span class="m">12.1</span>. '
         'With its low <span class="m">α</span>, the method responded only weakly to the jump in the second observation.'),
        ('An analyst splits a monthly sales series at random into 80% training and 20% test data and finds a very low error. '
         'Why is this result unreliable, and what is the correct approach?',
         'The test months fall between neighboring months in the training set, so the model knows the values on either side '
         '(information leaks from the future) and the error looks optimistic. The correct approach is a time-based split or '
         'rolling-origin validation, in which training always precedes testing. The result should also be compared with '
         'the naive or seasonal naive forecast.'),
    ],
    ileri=[
        'R. J. Hyndman and G. Athanasopoulos, <em>Forecasting: Principles and Practice</em> (3rd ed., 2021): decomposition, '
        'exponential smoothing, ARIMA and rolling-origin validation in a practical presentation that is free to read online.',
        'G. E. P. Box, G. M. Jenkins, G. C. Reinsel and G. M. Ljung, <em>Time Series Analysis: Forecasting and Control</em> '
        '(5th ed., 2015): the original source of the ARIMA model-building methodology.',
        'R. H. Shumway and D. S. Stoffer, <em>Time Series Analysis and Its Applications</em> (4th ed., 2017): '
        'autocorrelation, AR models, state-space models and spectral analysis at a more theoretical level.',
    ],
)
