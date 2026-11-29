# Long-term daily prediction of saltwater intrusion based on the long memory-double autoregressive model

Kairong Lina,b,c, Shuai Weia, Tongfang Li $\oplus _ { \tt D , b , c , \star }$ , Tian Land and Xinjun Tue,f,g 

a Center for Water Resources and Environment, and Guangdong Key Laboratory of Marine Civil Engineering, School of Civil Engineering, Sun Yat-Sen University, Guangzhou 510275, China 

b State Key Laboratory for Tunnel Engineering, Guangzhou 510275, China 

c Guangdong Engineering Technology Research Center of Water Security Regulation and Control for Southern China, Guangzhou 510275, China 

d School of Water and Environment, Chang’an University, Xi’an 710054, China 

e Center of Water Resources and Environment, School of Civil Engineering, Sun Yat-Sen University, Guangzhou 510275, China 

f Center of Water Security Engineering and Technology in Southern China of Guangdong, Guangzhou 510275, China 

g Guangdong Laboratory of Southern Ocean Science and Engineering, Zhuhai 519000, China 

*Corresponding author. E-mail: litf9@mail2.sysu.edu.cn 

TL, 0009-0008-2172-3781 

# ABSTRACT

Existing research on saltwater intrusion faces key challenges, including limited accuracy and difficulty in long-term prediction. This study introduces a long memory-double autoregressive (LMDAR) model based on fractional differencing, designed for daily prediction of hours exceeding the chloride threshold. Four salinity monitoring stations in the Pearl River Estuary were selected as case study stations. The model’s performance was evaluated and compared with the double autoregressive (DAR) model, the long short-term memory (LSTM) model, and the gated recurrent unit (GRU) model using Nash–Sutcliffe efficiency (NSE), mean absolute error, and percent bias across different lead times. The results indicate that in short-term predictions (1 and 3 days), the prediction accuracy of the LMDAR, LSTM, and GRU models is comparable, with NSE values exceeding 0.7 at all four example stations and reaching up to 0.93. In long-term predictions (7, 15, and 30 days), the LMDAR model consistently achieved NSE values above 0.51 across the four stations, with the highest reaching 0.82. The LMDAR thus proves to be an effective tool for predicting hours exceeding the chloride threshold, demonstrating strong short-term performance and reliable long-term prediction capability. 

Key words: daily prediction, double autoregressive model, long memory, saltwater intrusion 

# HIGHLIGHTS

• The long memory-double autoregressive (LMDAR) model was introduced for the long-term prediction of saltwater intrusion. 

• The prediction accuracy of daily hours exceeding the chloride threshold was improved by incorporating the long memory characteristics of the series. 

• The LMDAR model outperforms the DAR, LSTM, and GRU models in long-term predictions of daily hours exceeding the chloride threshold. 

# GRAPHICAL ABSTRACT

Long-TermDailyPredictionofSaltwaterIntrusion BasedontheLongMemory-DoubleAutoregressiveModel 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/6e57bc48762303ba2ae28a8bc38e9d804a2ca07e780a4c3300a8289275458e48.jpg)



CONCLUSION: TheLMDARmodel improvesthe prediction accuracy of hoursexceedingthechloridethreshold inthe Pearl River Estuary,demonstrating strong short-term performanceand reliable long-termpredictioncapability.


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/d63539f2a08dc155b369c3ecd3e86759fc27fda839223f03f6e60ae7717051f8.jpg)


# INTRODUCTION

Estuarine regions are typically densely populated. However, saltwater intrusion has significantly impacted water resource supply in these areas (Agoubi 2021). Saltwater intrusion is a natural phenomenon unique to estuaries, influenced by geomorphological factors, such as estuarine topography and riverbed slope, as well as external forces, including runoff, tides, sea level, wind, and waves. These factors drive the upstream movement of high-salinity water masses along tidal channels, causing salt diffusion and freshwater–saltwater mixing, which ultimately leads to salinization of upstream river water. In recent years, the impacts of climate change, sea level rise, and increased water extraction have exacerbated the challenges posed by saltwater intrusion, severely threatening water supply security (White Jr et al. 2022). Therefore, predicting saltwater intrusion to inform decision-making is crucial for optimizing water resource allocation. 

Methods for predicting saltwater intrusion are mainly divided into process-driven models (Yu et al. 2016; Gong et al. 2018; Lal & Datta 2018) and data-driven models (Roy & Datta 2020; Faal et al. 2022; Yin et al. 2024). Process-driven models simulate water flow patterns and salinity distribution by solving variable flow and solute transport equations (Wang et al. 2015). The construction of these models requires extensive prior knowledge, and a lack of understanding of the processes involved may lead to significant biases. Moreover, these models are characterized by highly detailed and complex simulations, which come with substantial computational costs. Building process-driven models also demands large amounts of data regarding boundary and initial conditions, including freshwater inputs, tidal influences, wind effects, and riverbed topography, sometimes encompassing all possible sources of salinity (Hu et al. 2019). However, the availability of data required for model construction is often limited, forcing simplifications in the models. In contrast, data-driven models are built based on available data and are more adaptable to data limitations. These models do not require detailed knowledge of the physical transport processes but instead establish mathematical relationships between saltwater and external factors (e.g., flow, meteorological conditions) or capture its temporal variations (Lu et al. 2021). Therefore, data-driven models offer a more straightforward modeling process, making them more practical for real-world applications, as they can be quickly developed and deployed to meet operational demands. 

Data-driven models primarily include machine learning models and statistical models. Machine learning models, such as artificial neural networks, support vector machines, and deep learning, have been applied in various fields (Daneshfaraz et al. 2021a, b; Guerra-Chanis et al. 2022; Hoai et al. 2022; Aminvash et al. 2024; Roy et al. 2024). Machine learning models possess strong capabilities in capturing complex nonlinear relationships and constructing highly accurate mapping functions tailored to the characteristics of the dataset. However, these models are highly sensitive to data quantity, and in practice, overfitting or underfitting can significantly affect predictive accuracy (Anil & Singh 2023). Moreover, the complexity achievable by machine learning models is proportional to computational performance, leading to longer computation times to ensure high-precision results (Makridakis et al. 2023). Compared with machine learning models, statistical models not only rely on the statistical relationships between inputs and outputs but also account for various characteristics of time series data. As a result, they provide a more robust foundation for modeling, with simpler mathematical forms, lower computational requirements, and faster computation speeds. The double autoregressive (DAR) model proposed by Ling & Li (2008), a 

type of statistical model, has been applied to time series prediction in several domains, but its application in saltwater intrusion prediction has yet to be fully validated (Wang & Liu 2019; Hansen 2021). Therefore, we constructed the long memorydouble autoregressive (LMDAR) model, based on the DAR model and the characteristics of the daily series of hours with excessive chlorine concentration, to predict daily saltwater intrusion levels. 

In time series analysis, differencing is used to transform a non-stationary series into a stationary one (Myronidis et al. 2018; Yan et al. 2022). However, integer differencing can eliminate long memory information in the time series, resulting in a loss of critical information that affects the accuracy of time series modeling and prediction (O’Connell et al. 2016; Mehdizadeh et al. 2019). Therefore, models based on integer differencing may introduce structural biases. In contrast, fractional differencing methods can minimize data loss while utilizing all prior data to describe long memory characteristics (Montanari et al. 1997; Papacharalampous & Tyralis 2020). The short-term and long-term memory processes in time series are closely related to the properties of the autocorrelation function; the autocorrelation for short memory decays rapidly with increasing lags, while that for long memory decays slowly. Traditional time series models fail to capture long memory characteristics, whereas fractional differencing models effectively address this limitation. Compared with the traditional DAR model, the LMDAR model introduces a fractional differencing mechanism that enhances predictive performance by capturing the long memory characteristics of time series. In contrast to the autoregressive fractionally integrated moving average (ARFIMA) model, which effectively handles long memory characteristics, the LMDAR model additionally incorporates a DAR structure to model time-varying volatility, enabling more flexible modeling of both the mean and variance components. This dual capability allows the LMDAR model to better capture the stochastic behavior of highly dynamic systems. Compared with hybrid or deep learning models, the LMDAR model maintains statistical rigor while requiring less data and fewer hyperparameter adjustments. Therefore, by integrating long memory properties and volatility modeling within a unified framework, the LMDAR model offers practical advantages for the reliable long-term prediction of daily hours exceeding the chloride threshold caused by saltwater intrusion. 

The prediction period is a critical issue in saltwater intrusion prediction. In this study, lead time refers to the forecasting horizon, which is the length of the predicted time series beyond the last moment of the input series. A longer lead time can provide earlier warnings for water resource scheduling, freshwater intake protection, and mitigation of potential impacts on water supply security (Liu & Liu 2014; Zhou et al. 2017). Timely predictions enable decision-makers to take proactive measures, such as adjusting upstream flow, optimizing reservoir operations, or formulating emergency response plans. Thus, predictions of saltwater intrusion for the upcoming month are particularly important. Existing studies on saltwater intrusion primarily focus on predicting salinity levels on daily and hourly scales (Yoon et al. 2017; Zhou et al. 2020), but their short prediction periods and limited accuracy have restricted their practical application. Some studies have successfully predicted monthly saltwater intrusion levels using monthly feature values (Lu et al. 2021). In addition, existing studies mainly focus on predicting future chloride concentrations and are unable to provide more precise exceedance times. Our research aims to improve both predictive accuracy and prediction period by providing detailed daily predictions of the duration of saltwater intrusion to better serve water resource management needs. 

This study focuses on the characteristics of the daily hours exceeding the chloride threshold and develops the LMDAR model based on the DAR model to predict the daily duration of saltwater intrusion. The accuracy of the LMDAR model under different prediction periods is evaluated to provide detailed daily predictions of saltwater intrusion duration. Through predictive analysis using examples and comparisons with other models, we demonstrate the superiority and effectiveness of the LMDAR model in predicting daily saltwater intrusion duration. 

# MATERIALS AND METHODS

The framework diagram for long-term dynamic daily prediction of saltwater intrusion using the LMDAR model is shown in Figure 1, and the detailed methodology is described in the following subsections. 

# Construction of the LMDAR model and the DAR model

# Stationarity analysis of saltwater intrusion time series

This study employs the Kwiatkowski-Phillips-Schmidt-Shin (KPSS) method for stationarity testing. The KPSS test posits a stationary stochastic process as the null hypothesis for the first time (Kwiatkowski et al. 1992). In the KPSS test, we consider 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/0c0b080f290f9c0cb7e80f6c8544ee1863d8e22f62aba18245022cb730916ece.jpg)



Figure 1 | The framework diagram for long-term dynamic daily prediction of saltwater intrusion using the LMDAR model.


a regression equation that includes both a constant term and a trend term, represented as follows: 

$$
y _ {t} = \alpha + \delta t + \varepsilon_ {t} \tag {1}
$$

where $y _ { t }$ denotes the time series, $\alpha$ is a constant, $\delta t$ is the time trend term, and $\varepsilon _ { t }$ represents the random disturbance term. Ordinary least squares estimation is applied to the above equation to obtain the residuals $\varepsilon _ { t }$ . The cumulative sum of the residuals $S ( t )$ is calculated as follows: 

$$
S (t) = \sum_ {i = 1} ^ {t} \varepsilon_ {i} \tag {2}
$$

where $\varepsilon _ { i }$ is the residual at time i. We define the statistical characteristic value $Z$ for the residual series as follows: 

$$
Z = \sum_ {t = 1} ^ {T} \frac {S ^ {2} (t)}{T ^ {2} f _ {0}} \tag {3}
$$

where $f _ { 0 }$ is the estimated spectral density of the residuals at frequency zero. 

# Verification of long memory effects and lagged responses in saltwater intrusion

Hurst proposed the rescaled range (R/S) method to compute the Hurst index as a means to test for this property (Hurst 1951). The Hurst index is calculated as follows: 

The time series of length $N$ is divided into consecutive subintervals ${ \cal I } _ { a } ( a = 1 , \ \ldots , A )$ of length $n$ , and the values in $\pmb { I _ { a } }$ are denoted as $R _ { k , a } ( k = 1 , \ . . . , n )$ . Each subinterval is mean-centered, and the cumulative deviation is calculated as 

$$
X _ {N, a} = \sum_ {k = 1} ^ {N} \left(R _ {k, a} - \frac {1}{N} \sum_ {k = 1} ^ {n} R _ {k, a}\right) \tag {4}
$$

The range within each subinterval is calculated as 

$$
R _ {a} = \max  \left(X _ {k, a}\right) - \min  \left(X _ {k, a}\right) \tag {5}
$$

The rescaled range value for each subinterval is 

$$
(R / S) _ {a} = R _ {a} / S _ {a} \tag {6}
$$

where 

$$
S _ {i} = \sqrt {\frac {1}{n} \sum_ {k = 1} ^ {n} \left(R _ {k , i} - \frac {1}{n} \sum_ {k = 1} ^ {n} R _ {k , a}\right) ^ {2}} \tag {7}
$$

where $i = 1 , ~ . . . , A$ $i = 1$ . The average rescaled range across all subintervals is 

$$
(R / S) _ {n} = \frac {1}{A} \sum_ {k = 1} ^ {A} (R / S) _ {k} \tag {8}
$$

The relationship between the average rescaled range and $n$ is as follows: 

$$
\log (R / S) _ {n} = \log (C) + H \cdot \log (n) \tag {9}
$$

where $H$ is the Hurst index and $C$ is a constant. 

# Normalization of seasonal fluctuations in saltwater intrusion

For a given raw time series $X _ { t }$ , the seasonal normalization is expressed as follows: 

$$
\mu^ {m} = \frac {1}{N} \sum_ {n = 1} ^ {N} X _ {t} ^ {(n, m)} \tag {10}
$$

$$
\sigma^ {m} = \sqrt {\frac {1}{N} \sum_ {n = 1} ^ {N} \left(X _ {t} ^ {(n , m)} - \mu^ {m}\right) ^ {2}} \tag {11}
$$

where $X _ { t } ^ { ( n , m ) }$ , $n = 1$ , 2, . . . , N; $m = 1$ , 2, . . . , M represents the value of the raw time series on the $m$ -th day of the $_ n$ -th year, with $M = 3 6 6$ for leap years and $M = 3 6 5$ for common years. Here, $\mu ^ { m }$ and $\sigma ^ { m }$ denote the seasonal mean and variance, respectively. The seasonally normalized time series $Y _ { t }$ is represented as follows: 

$$
Y _ {t} ^ {(n, m)} = \frac {X _ {t} ^ {(n , m)} - \mu^ {m}}{\sigma^ {m}} \tag {12}
$$

# Stationarization of non-stationary saltwater intrusion series through trend balancing and information loss minimization

Typically, a first-order differencing is sufficient to meet the stationarity requirement, expressed as 

$$
y _ {t} = \Delta Y _ {t} = Y _ {t} - Y _ {t - 1} \tag {13}
$$

where $Y _ { t }$ is the time series after removing seasonal effects, and $y _ { t }$ is the first-order differenced time series. 

The calculation for fractional differencing is given by (Montanari et al. 1997; Papacharalampous & Tyralis 2020) 

$$
y _ {t} = (1 - L) ^ {d} Y _ {t} \tag {14}
$$

where $y _ { t }$ is the fractional differenced time series, $Y _ { t }$ is the deseasonalized time series, $L$ is the lag operator (satisfying $L y _ { t } = y _ { t - 1 } )$ ), and $d$ is the order of differencing within the range (0, 1). For computational convenience, we can expand $( 1 - L ) ^ { d }$ as follows: 

$$
(1 - L) ^ {d} = 1 - d L + \frac {d (d - 1) L ^ {2}}{2 !} + \frac {d (d - 1) (d - 2) L ^ {3}}{3 !} + \dots \tag {15}
$$

Substituting the expansion in Equation (15) into Equation (14): 

$$
\left\{ \begin{array}{l} y _ {t} = \left[ 1 - d L + \frac {d (d - 1) L ^ {2}}{2 !} - \frac {d (d - 1) (d - 2) L ^ {3}}{3 !} + \dots \right] Y _ {t} \\ y _ {t} = Y _ {t} - d Y _ {t - 1} + \frac {d (d - 1) Y _ {t - 2}}{2 !} - \frac {d (d - 1) (d - 2) Y _ {t - 3}}{3 !} + \dots \end{array} \right. \tag {16}
$$

In practice, the differencing process requires information from an infinite number of preceding observations, which is impractical. Thus, we approximate this using: 

$$
\left\{ \begin{array}{c} y _ {t} = \sum_ {k = 0} ^ {t} \omega_ {k} Y _ {t - k} \\ \omega_ {k} = - \omega_ {k - 1} \frac {d - k + 1}{k} \end{array} \right. \tag {17}
$$

where $\omega _ { k }$ is the weight coefficient for different instances of $Y _ { t } , k$ is the time lag, and $d$ is determined by the Hurst index -0.5. This equation illustrates that the value at time $t$ is influenced by all previous values, with the weight coefficients $\omega _ { k }$ decreasing as the lag increases, effectively capturing the long memory characteristic of the time series. 

In this study, the applications of integer differencing and fractional differencing are parallel. The stationary series for constructing the LMDAR model is obtained through fractional differencing, while the input data for the DAR model is derived from a stationary series obtained through integer differencing. 

# Matching of model parameters with saltwater intrusion driving mechanisms

The LMDAR model is formulated as follows (Ling & Li 2008): 

$$
y _ {t} = \alpha_ {0} + \sum_ {j = 1} ^ {p} \alpha_ {j} y _ {t - j} + \varepsilon_ {t} \sqrt {\omega + \sum_ {j = 1} ^ {p} \beta_ {j} y _ {t - j} ^ {2}} \tag {18}
$$

where $\alpha _ { 0 }$ and $\omega$ are constant terms; $p$ is the order of the model; $\alpha _ { j }$ and $\beta _ { j }$ are the coefficients for the mean and variance components of the model, respectively; and $\scriptstyle \varepsilon _ { t }$ denotes the model’s residual sequence. 

Let $\theta$ represent the unknown parameter set (excluding $\alpha _ { 0 }$ ), specifically $\begin{array} { r } { \theta = ( \alpha ^ { \mathrm { T } } , \beta ^ { \mathrm { T } } ) ^ { \mathrm { T } } } \end{array}$ , with true values denoted as $\mathbf { \theta } _ { 0 } = ( \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } _ { 0 } ^ { \mathrm { T } } , \mathbf { \alpha } \mathbf { \delta } _ { 0 } ^ { \mathrm { T } } ) ^ { \mathrm { T } }$ . Within the parameter set $\theta$ , ${ \pmb { \alpha } } = ( \alpha _ { 1 } , \alpha _ { 2 } , \ldots , \alpha _ { p } ^ { \mathrm { T } } )$ and $\pmb { \delta } = ( \omega , \beta _ { 1 } , \beta _ { 2 } , . . . , \beta _ { p } ^ { \mathrm { T } } )$ indicate the coefficients for the conditional mean and variance of the model, respectively. $u _ { t } ( \theta )$ and $h _ { t } ( \theta )$ represent the conditional mean $u _ { t }$ and conditional variance $h _ { t }$ of the model under the parameters. 

Assuming that the time series $\{ y _ { 1 }$ $\{ y _ { 1 } , \ y _ { 2 } , \ . . . , y _ { n } \}$ is generated by Equation (18), with the residuals following a standard normal distribution with mean 0 and variance 1, the log-likelihood function $\operatorname { L n } ( \theta )$ can be expressed as 

$$
\operatorname {L n} (\theta) = \sum_ {t = 1} ^ {T} l _ {t} (\theta) \tag {19}
$$

$$
l _ {t} (\theta) = - \frac {1}{2} \log h _ {t} (\theta) - \frac {\left[ y _ {t} - u _ {t} (\theta) \right] ^ {2}}{2 h _ {t} (\theta)} \tag {20}
$$

Through derivation, $u _ { t }$ and $h _ { t }$ can be expressed as 

$$
u _ {t} = \sum_ {j = 1} ^ {p} \alpha_ {j} y _ {t - j} \tag {21}
$$

$$
h _ {t} = \omega + \sum_ {j = 1} ^ {p} \beta_ {j} y _ {t - j} ^ {2} \tag {22}
$$

Given the initial observation $y _ { 0 }$ , the pseudo-maximum likelihood estimate of the parameters $\theta$ can be defined as 

$$
\widehat {\theta} _ {n} = \underset {\theta \in \Theta} {\arg \max } \operatorname {L n} (\theta) \tag {23}
$$

In practice, the optimization is performed using the minimize function from the Python scipy library to minimize the negative log-likelihood function, ensuring the parameters remain within specified bounds. Specifically, $\pmb { \alpha }$ can take any value in the real number domain, while d must be positive. 

# Dynamic prediction of saltwater intrusion exceedance hours at multiple lead times

After obtaining the model parameters, the expected value of the next time series can be predicted using the model structure as follows: 

$$
y _ {t + 1} = \left(\widehat {\phi_ {0}} + \sum_ {j = 1} ^ {p} \widehat {\alpha_ {j}} y _ {t - j}\right) \tag {24}
$$

where $y _ { t + 1 }$ is the predicted value for the next time step, $\widehat { \phi _ { 0 } }$ is the estimated constant term from the LMDAR model, $p$ is the model order, and $\widehat { \alpha } _ { j }$ are the estimated coefficients for the conditional mean of the model. 

Since the input data for the model are the series after seasonal standardization and differencing, it is necessary to restore the predicted value $y _ { t + 1 }$ to its original scale. The restoration process for first-order differencing is as follows: 

$$
y _ {t + 1} ^ {\prime} = y _ {t + 1} + Y _ {t} \tag {25}
$$

where $y _ { t + 1 } ^ { \prime }$ is the predicted value after differencing restoration, and $Y _ { t }$ is the observed value at time $t$ in the seasonally normal-þized series. 

The seasonal normalization restoration is expressed as follows: 

$$
Y _ {t + 1} ^ {\prime} = y _ {t + 1} ^ {\prime} \times \sigma^ {m} + \mu^ {m} \tag {26}
$$

where $Y _ { t + 1 } ^ { \prime }$ is the final restored predicted value, and $\mu ^ { m }$ and $\sigma ^ { m }$ are the seasonal mean and variance, respectively. 

Additionally, since the prediction targets the daily hours of chloride exceedance, the predicted values must be constrained within the range [0,24]. 

In summary, the saltwater intrusion prediction steps based on the LMDAR model are as follows: 

Step 1: Perform seasonal standardization on the daily hours exceeding the chloride threshold series. 

Step 2: Conduct a stationarity test on the seasonally standardized series, and calculate the Hurst index to analyze its long memory characteristics. If the series is non-stationary, apply fractional differencing and retest stationarity until the series becomes stationary. 

Step 3: Build the LMDAR model based on the stationary series obtained from fractional differencing and perform predictions at different lead times. 

Step 4: Sequentially apply inverse differencing and inverse seasonal standardization to the predicted results to obtain the final forecasts. 

The model code is available from https://doi.org/10.5281/zenodo.15846147. 

# Comparison of machine learning capabilities in capturing long memory and nonlinearity in saltwater intrusion series

The long short-term memory (LSTM) model is a special type of recurrent neural network (RNN) (Hochreiter & Schmidhuber 1997), suitable for handling tasks involving time series data (Xu et al. 2022; Yin et al. 2022). The gated recurrent unit (GRU) model is another variant of RNN designed for handling long time series (Cho et al. 2014). Therefore, in this study, both LSTM and GRU are applied to saltwater intrusion prediction, and their performance is compared. 

In this study, both the LSTM and GRU models were implemented using the PyTorch framework on Python 3.8, with identical parameter settings (Table 1). All input data were normalized before being fed into the models. Each model was trained for 100 epochs. The Adam optimizer was employed with a learning rate scheduler, starting from an initial learning rate of 0.001 and a decay factor of 0.1. The mean squared error (MSE) was used as the loss function. In addition, to mitigate overfitting during training, a dropout rate of 0.2 was applied to enhance the generalization ability of the model. The training process was repeated five times, and the best result was selected for analysis. 

# Multidimensional performance evaluation of prediction models

To evaluate the prediction results, we used the NSE, mean absolute error (MAE), and Pbias as performance metrics, calculated as follows: 

$$
\mathrm {N S E} = 1 - \frac {\sum_ {i = 1} ^ {n} \left(P _ {i} - O _ {i}\right) ^ {2}}{\sum_ {i = 1} ^ {n} \left(O _ {i} - \bar {O}\right) ^ {2}} \tag {27}
$$

$$
\mathrm {M A E} = \frac {1}{n} \sum_ {i = 1} ^ {n} \left| P _ {i} - O _ {i} \right| \tag {28}
$$

$$
P \text {b i a s} = 1 0 0 \times \frac {\bar {P} - \bar {O}}{\bar {O}} \tag {29}
$$

where $O _ { i }$ represents the observed data, $P _ { i }$ denotes the predicted data, $\bar { O }$ is the mean of the observed data, and $\bar { P }$ is the mean of the predicted data. 

NSE assesses the overall fit of the predicted series to the observed series but is less sensitive to small systematic errors (Krause et al. 2005; Jain & Sudheer 2008; Gupta et al. 2009). MAE provides an unbiased measure of average absolute error between predicted and observed values (Chai & Draxler 2014). Pbias reflects the tendency of predicted values to be larger or smaller than observed values (Gupta et al. 1999). Thus, we selected these three metrics for a comprehensive evaluation of the prediction results. 

# Details on the study area

The Pearl River Estuary is one of the most densely populated and economically developed regions in China, as well as one of the most complex estuaries in the world (Xu et al. 2015; Lin et al. 2017). With socioeconomic development, human activities have significantly impacted the natural conditions of the Pearl River Estuary, leading to increased frequency of saline tidal events in the Pearl River Delta. The patterns of upstream intrusion, extent of influence, intensity, and development trends are concerning, posing significant challenges to urban water supply security. The main tributaries of the Pearl River include the Xijiang River, the Dongjiang River, and the Beijiang River. The Modaomen Channel, located downstream of the Xijiang River, is the largest tributary in the Pearl River basin, accounting for approximately $2 8 . 3 \%$ of the river’s flow (Zhou et al. 2006). The Modaomen Channel serves as the primary drinking water source for cities such as Jiangmen, Zhongshan, Zhuhai, and Macao, playing a vital role in providing water for both domestic and industrial needs (Zhou et al. 2006). 


Table 1 | Model configuration parameters for LSTM and GRU architectures


<table><tr><td>Model</td><td>Hidden layers</td><td>Hidden layer size</td><td>Input time step</td><td>Drop out</td><td>Batch size</td></tr><tr><td>LSTM</td><td>2</td><td>64</td><td>30</td><td>0.2</td><td>2</td></tr><tr><td>GRU</td><td>2</td><td>64</td><td>30</td><td>0.2</td><td>2</td></tr></table>

However, significant changes in saltwater intrusion in the Modaomen Channel have been observed, characterized by earlier onset, prolonged duration, extensive upstream penetration, and a wide area of impact, severely disrupting normal water supply and complicating precise management (Zhang et al. 2013). Additionally, the complex geometry and depth of the Modaomen Channel make it challenging to construct effective process-driven models (Luo et al. 2007). Therefore, the Modaomen Channel represents an ideal study area for developing data-driven models. The location of the Modaomen Channel and salinity monitoring stations is shown in Figure 2. 

# Data collection

This study focuses on the Dachongkou Sluice as the primary research area, with extended applications at the Doumen Bridge, Majiao Sluice, and Lianshiwan Sluice monitoring stations. Data on daily exceedance hours of chloride concentrations from the four salinity monitoring stations (Dachongkou Sluice, Doumen Bridge, Majiao Sluice, and Lianshiwan Sluice) from 2005 to 2023 were utilized. The saltwater intrusion data used in this study were provided by the Zhongshan Water Authority. There are 6,940 data for each station. The period from 2005 to 2015 was designated as the training period, while 2016–2023 served as the validation period. Additionally, since there were days when the chloride concentration did not exceed the threshold, resulting in zero exceedance hours, a value of 0.001 was added to the time series during preprocessing to ensure the algorithm’s proper functioning. After the preprocessing and prediction procedures, an inverse transformation was applied to the resulting series, and the added 0.001 was subtracted. 

# RESULTS

# Analysis of the characteristics of daily hours exceeding the chloride threshold

We conducted seasonal normalization, integer differencing, and fractional differencing on the daily hours exceeding the chloride threshold for the Dachongkou Sluice measurement station. The results were subjected to stationarity testing. The Hurst index and KPSS test results for the original series and the series processed by different methods are presented in Table 2. The numerical variations of the original series and the processed series are illustrated in Figure 3. 

Previous studies have indicated that the occurrence of saltwater intrusion may be influenced by factors such as reduced upstream runoff, increased tidal amplitudes at the estuary, estuarine wind conditions, and climate change (Gong et al. 2014), suggesting a potential seasonal variation in saltwater intrusion. As shown in the variation process of the original series in Figure 3(a), there is indeed a significant seasonal pattern in saltwater intrusion. The Hurst index of the original series is calculated to be 0.549, and the KPSS test yields a $p$ -value $< 0 . 0 5$ , indicating the presence of long memory and non-stationarity in saltwater intrusion over a long time scale. Seasonal normalization was applied to remove the seasonality 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/6c02aa97446ed3fc9158b268860e6a47e0365b0d7b59fec82c43f0b79f78c5a7.jpg)



Figure 2 | The locations of the Modaomen Channel and salinity monitoring stations (The left figure shows the main river systems of the Pearl River Basin and its location within China, while the right figure shows the Modaomen Channel and the location of the salinity monitoring stations).



Table 2 | Hurst index and KPSS test results for the original series and series processed by different methods


<table><tr><td>Indicator type</td><td>Original series</td><td>Seasonal normalized series</td><td>Integer difference series</td><td>Fractional difference series</td></tr><tr><td>Hurst index</td><td>0.549</td><td>0.551</td><td>0.509</td><td>0.546</td></tr><tr><td>Test statistics</td><td>0.927</td><td>1.268</td><td>0.007</td><td>0.235</td></tr><tr><td>p-value</td><td>&lt;0.05</td><td>&lt;0.05</td><td>&gt;0.05</td><td>&gt;0.05</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/b70120527d65170e248abfd42b547a6fcf8422aa2d470e97fbaba7cd3199058d.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/6284031f2cf5268b308887f7a754c305f7763476a625cf7af597cf5cc2d772e9.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/b9d4518f9d0b2d2ec2c6ac134ecbd19b0cfeab4fb0a36715f5504c27af1ce295.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/aec4bf199276ccdedd51336d84c89da5efa68501c5cefd1045ac3e5ca9a492c2.jpg)



Figure 3 | Numerical variation processes of the original series and series processed by different methods. (a) Original series; (b) seasonally normalized series; (c) integer differenced series; and (d) fractionally differenced series.


from the original series, resulting in a seasonally normalized series, which was then analyzed for long memory and stationarity. When the Hurst index is between 0.5 and 1, the time series demonstrates long memory, where future increments are positively correlated with past increments; an upward trend in the past series suggests a similar trend in the future series. The closer the Hurst index is to 1, the stronger the long memory characteristic (Ghosh & Bouri 2022). The Hurst index of the seasonally normalized series increased to 0.551, suggesting a slight enhancement in long memory. However, the $p$ -value obtained from the stationarity test for the seasonally normalized series remains below 0.05, indicating that seasonal normalization does not fully achieve stationarity. Subsequently, both integer differencing and fractional differencing were applied to the seasonally normalized series for comparison. The $p$ -values from the stationarity tests for both the integer differenced and fractional differenced series are ${ > } 0 . 0 5$ , confirming that both processed series are stationary. Notably, the Hurst index of the integer differenced series significantly decreases compared with the seasonally normalized series, while the Hurst index of the fractional differenced series remains closer to that of the seasonally normalized series. The integer differencing method, while addressing non-stationarity to create a stationary series, also eliminates long memory information from the time series. In contrast, fractional differencing minimizes the loss of data information. Therefore, the LMDAR model based on fractional differencing effectively utilizes past data to describe long memory characteristics. 

# Prediction evaluation of different model orders and lead times

In the aforementioned study, we analyzed the characteristics of the daily hours exceeding the chloride threshold and performed seasonal normalization, integer differencing, and fractional differencing on the original exceedance hours series, ultimately obtaining a stationary series. Based on these results, we constructed LMDAR models with orders ranging from 1 to 30 and conducted predictions for lead times of 1, 3, 7, 15, and 30 days. This aimed to explore the predictive capability of the LMDAR model at different lead times and to identify the optimal model order. The NSE, MAE, and Pbias of the LMDAR models with different orders for lead times of 1, 3, 7, 15, and 30 days are illustrated in Figure 4. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/4b73d13ceb9b364fd441381d30dc88d57b55fc78f9319ffb6e6160d643cb89ce.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/0a96fd7457609ebefe8bf6d71b1b75fd75d6fc99ad839cb4e0940689b36fba74.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/15d7f99e8438b21efa2a309140b3c0322d90477cb97aef8c062022ee2ee8981a.jpg)



Figure 4 | NSE, MAE, and Pbias of the validation period predictions for the LMDAR model with orders ranging from 1 to 30 at different lead times (1, 3, 7, 15, and 30 days).


The evaluation metrics from Figure 4 indicate that both the model order and the length of the lead times significantly impact the prediction results. Overall, as the model order increases, the prediction accuracy exhibits a rising trend. However, when the model order is ${ < } 8$ , there are substantial fluctuations in prediction accuracy, and even a decrease in precision is observed. Notably, at a lead time of 30 days, the NSE ranges from 0.500 to 0.699, the MAE ranges from 2.71 to 3.98, and the Pbias ranges from $- 4 . 7 3$ to $4 1 . 2 5 \%$ . Once the model order reaches 8, the variation in prediction accuracy for all lead times gradually decreases, with NSE fluctuations within 0.04, MAE fluctuations within 0.2, and Pbias fluctuations within $1 \%$ . 

To make the model’s prediction results more applicable to practical applications, a comprehensive evaluation of prediction accuracy across different lead times is necessary, especially for lead times of 15 and 30 days. The results in Figure 4 indicate that the predictive accuracy of the LMDAR model increases with model order, though the increment is modest. Considering both the predictive accuracy and complexity of the model (see Supplementary Material S1), we determine that the optimal model order for the application of the LMDAR model at the Dachongkou Sluice is 13. For this order, the prediction results yield an NSE of 0.754 for a lead time of 15 days and an NSE of 0.709 for a lead time of 30 days. In the model performance comparison, the order of the LMDAR model was also set to 13. 

# Comparative evaluation of the prediction performance of different models

To fully understand the advantages and limitations of the LMDAR model, we developed the DAR, LSTM, and GRU models and conducted predictions for daily exceedance hours under lead times of 1, 3, 7, 15, and 30 days. The NSE, MAE, and Pbias results for the four models during the validation period are presented in Figure 5. 

Based on the validation metrics in Figure 5, it is evident that the LMDAR model demonstrates superior performance. In short-term predictions (1 and 3 days), the LSTM and GRU models demonstrate accuracy comparable to that of the LMDAR model. However, when the lead time exceeds 7 days, both models exhibit a noticeable decline in NSE, consistently falling more than 0.1 below that of the LMDAR model. The MAE values of LSTM and GRU also remain higher than those of LMDAR, reaching 3.5 and 3.4, respectively, at a 30-day lead time. Moreover, the negative Pbias values across all lead times indicate a systematic underestimation of the observed values by LSTM and GRU, a tendency that becomes more pronounced with increasing lead time. 

To further investigate the differences in the models’ ability to predict hours exceeding the chloride threshold, we compared the prediction results of the four models against observed data for two distinct periods during the validation phase. The first period (August 2016–May 2017) features significant fluctuations in the observed exceedance hours, while the second period (August 2022–May 2023) primarily consists of peak exceedance hours (24 h). Figures 6 and 7, respectively, present the prediction results for the two periods. The heatmap calendar view illustrates the temporal differences between the predicted and observed series, while the violin plot depicts the differences in their value distributions. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/9175041f5e7a3f5571a49cb5fa800be28fdd2f8f6566a137f1ec26ca4ff8dbac.jpg)



Figure 5 | NSE, MAE, and Pbias of LMDAR, DAR, LSTM, and GRU models during the validation period for lead times of 1, 3, 7, 15, and 30 days. The variable types and ranges represented by the circles are consistent with the labels on the color bars. The size of each circle indicates the absolute value of the corresponding variable.


From Figure 6 (August 2016–May 2017), it is evident that the LMDAR model captures the fluctuations in the observed exceedance hours, especially at lead times of 1, 3, and 7 days. Notably, at 1- and 3-day lead times, the LMDAR model accurately predicts the timing of both peak and valley occurrences in the observed data, providing estimates close to the actual values. Additionally, the LMDAR model precisely predicts the sudden changes in exceedance hours, such as the transition from no exceedance to exceedance between September and October 2016, and from exceedance to no exceedance between March and April 2017. In contrast, the DAR model’s predictions tend to lag behind the observed peaks and valleys. LSTM and GRU also demonstrate high accuracy, effectively capturing the fluctuations in the observed values. At a 7-day lead time, the LMDAR model continues to perform well, although its accuracy declines slightly. The peaks become less sharp, and the timing of exceedance hours begins to shift, but the overall pattern remains relatively accurate. The DAR model, however, shows a marked decline in performance, with even more pronounced lag in peak prediction and increased mismatches during periods of lower exceedance hours. At this stage, LSTM and GRU begin to struggle in capturing the patterns of the observed sequence, with the predictions exhibiting oscillations that deviate from the observed data. When the lead time extends to 15 and 30 days, the LMDAR model’s accuracy decreases further but still retains a reasonable predictive capability. Its predictions tend to smooth the peaks and valleys, indicating limitations in capturing sharp changes over longer periods. It can also be observed from the violin plot that the LMDAR predictions are approximately 1 h lower than the observed values when the exceeding hours are greater than 16 h. Nonetheless, the general trends are preserved, suggesting that the LMDAR model can still retain useful information even in long-term predictions. In comparison, the DAR model performs poorly at these extended lead times. The prediction deviates significantly from the observed data, frequently predicting high exceedance hours during low-exceedance periods and vice versa, indicating a disconnection from the actual observations. The prediction results of LSTM and GRU exhibit pronounced oscillations. LSTM struggles to capture peak values, resulting in an overrepresentation of high values. In comparison, GRU captures more peaks than LSTM; however, its overall predictions remain biased low. In Figure 7 (August 2022–May 2023), the observed data mostly consist of peak exceedance hours (24 h), leading to higher model fitting across all four models compared with the first period. However, the accuracy of the models still declines as lead times increase, following similar trends observed in the previous period. 

In addition, to quantitatively evaluate the prediction accuracy, we calculated the proportion of correctly predicted exceedance hours within $\pm 1 \mathrm { { h } }$ for the LMDAR, DAR, LSTM, and GRU models under lead times of 1, 3, 7, 15, and 30 days (see Table 3). The results indicate that the LMDAR model demonstrates consistent stability and accuracy across different prediction periods and lead times. In particular, during the 2022–2023 period, the LMDAR model achieved over $6 6 \%$ accuracy across all lead times, with an outstanding performance of $7 0 . 1 \%$ for 30-day predictions. In contrast, the traditional DAR model showed generally lower accuracy in 2016–2017, with only the 1-day forecast slightly exceeding $3 3 . 2 \%$ , while all other lead times yielded accuracies below $3 1 \%$ . However, its performance improved in the 2022–2023 period, achieving 67.7 and $6 6 . 4 \%$ accuracy for 7- and 30-day forecasts, respectively, possibly due to changes in data characteristics. The 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/ae4fc0345dc826d06d102a202825a8fef0574a737c709e5b42b1310d2912276a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/aeff99d0e50a6e6c85644206fb65b00f460b73be4f06ad83d3a6a5725ffbc269.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/f25d76e88894a36ed690a81f2945b640a9031c6f6856456f9c3fecd7dd8bfb1e.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/4c36ad54e50be04cb9d5d9e801398d9723b1876996b25955052b306958c48fe9.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/537d7eb3c284fb1a5ce9b379a42104b10c0603da7abdd2434250ff56e10591d6.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/d08d25906a5027891d1a12062b0be73611d910d1f1ef3a439b4ffeef965a888e.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/0c65c70ef401a3cfb86dc5ac9ba55c97e5fac3fa11e8ec31474140e2cb60c117.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/3ee9d327ac53df0ea0fe5d76ea693a6dbcafc0585111e060e7c74989c6015297.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/12e7dffdac578b568caf6aa1b5c2dd6ab67ac847fd16d70487db296e5cdc903e.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/713032e8a6225efc266390db3f6e2a39e3e629f09fcb2435707661d51155f9ba.jpg)



Figure 6 | Comparison of LMDAR, DAR, LSTM, and GRU model predictions at lead times of 1, 3, 7, 15, and 30 days (from top to bottom) for the period from August 2016 to May 2017.


LSTM model performed best in short-term forecasting (1-day), with accuracies of 67.1 and $8 6 . 5 \%$ in the two evaluation periods. However, its accuracy declined rapidly with increasing lead times, dropping to 39.4 and $3 4 . 2 \%$ for the 30-day forecast. The GRU model generally underperformed compared with LSTM, with only $4 3 . 4 \%$ accuracy for the 1-day prediction in 2022–2023, and accuracies below $5 0 \%$ in long-term forecasts, showing substantial fluctuations. 

# Model application in different stations

The LMDAR model was applied to three salinity measurement stations: Doumen Bridge, Majiao Sluice, and Lianshiwan Sluice, to investigate its generalizability. In addition, the DAR, LSTM, and GRU models were applied to the same basins 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/4627bba17a235bf54a60e052a6e135b026ee5072cbf212544a2edfb4f526b1a6.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/b7cd91822d58d8f28bb542bdf3bd8f9992f4e9e6463a9ebcbd54fd6bef1e5769.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/f37752868d604270401cdbc3466ed2340f71972ce794cace5e7e8c4799656132.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/cd04b8f66be64c3ea516b7c5c35eadb69acdf9ba05c03b48d5130cfc1c81a867.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/a203d4701e50325b6785fce595ea2c25072acbefbaa660c5de0a6ef582e2899c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/eafe9ecefcad44bf6067afd0cde6c578b6a14d4e1d40edf876ded5345ee06c88.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/61f01992ac9dee49e8eb0f34d5b3f50db8e53c292667547f787b2a39f0162cab.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/8cc39a07306c8205565814d2c4a71ccf3f8049effb4f3a294872ee7dd93c43e6.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/e164a87c32e2ca05229bf1d541efce6637adedb6ae6e4f8a81879a22736f607d.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/708f00ca4312098ca373cfddbdeab3e34ab71e1f34125b9ad598e524f3623b74.jpg)



Figure 7 | Comparison of LMDAR, DAR, LSTM, and GRU model predictions at lead times of 1, 3, 7, 15, and 30 days (from top to bottom) for the period from August 2022 to May 2023.


for comparison with the LMDAR model’s prediction results. The results are shown in Figure 8, which provides a comprehensive evaluation of the four models – LMDAR, DAR, LSTM, and GRU – at the three stations (Doumen Bridge, Majiao Sluice, and Lianshiwan Sluice) across five different lead times (1, 3, 7, 15, and 30 days). The performance of the models was assessed using three common metrics: NSE, MAE, and Pbias. 

In short-term predictions (lead times of 1 and 3 days), the LMDAR model exhibits accuracy similar to that of LSTM and GRU, but shows a clear advantage over DAR. As the prediction lead time extended to 7 days, the prediction accuracy of all models declined, but LMDAR still maintained its lead. In long-term predictions (15 and 30 days), although the performance 


Table 3 | The proportion $( \% )$ of correct exceedance predictions within $\pm \nobreakspace 1$ h made by the LMDAR, DAR, LSTM, and GRU models at lead times of 1, 3, 7, 15, and 30 days during the two time periods


<table><tr><td>Periods</td><td>Lead times (days)</td><td>LMDAR</td><td>DAR</td><td>LSTM</td><td>GRU</td></tr><tr><td rowspan="5">August 2016-May 2017</td><td>1</td><td>63.5</td><td>33.2</td><td>67.1</td><td>62.5</td></tr><tr><td>3</td><td>55.3</td><td>28.9</td><td>54.6</td><td>48.4</td></tr><tr><td>7</td><td>48.7</td><td>26.6</td><td>45.4</td><td>45.7</td></tr><tr><td>15</td><td>53.3</td><td>26.6</td><td>41.8</td><td>48.1</td></tr><tr><td>30</td><td>49.4</td><td>30.9</td><td>48.4</td><td>47.7</td></tr><tr><td rowspan="5">August 2022-May 2023</td><td>1</td><td>76.6</td><td>75.9</td><td>86.5</td><td>43.4</td></tr><tr><td>3</td><td>72.1</td><td>27.6</td><td>42.4</td><td>57.2</td></tr><tr><td>7</td><td>68.8</td><td>67.7</td><td>35.2</td><td>35.5</td></tr><tr><td>15</td><td>66.8</td><td>25.3</td><td>33.9</td><td>34.5</td></tr><tr><td>30</td><td>70.1</td><td>66.4</td><td>34.2</td><td>35.2</td></tr></table>

of the LMDAR model declined, it still provided stable predictions. For the 15-day prediction, the LMDAR model’s NSE was 0.577 at Doumen Bridge, 0.591 at Majiao Sluice, and 0.628 at Lianshiwan Sluice. Even at the 30-day prediction, the NSE values remained above 0.5, surpassing the DAR model by more than 0.4 and exceeding the LSTM and GRU models by more than 0.1. The DAR model’s performance significantly deteriorated in this phase, with negative NSE values across all three stations. 

# DISCUSSION

In this study, an LMDAR model was developed based on the fractional differencing method to achieve both short-term and long-term predictions of daily hours exceeding the chloride threshold. Applied to the Dachongkou Sluice, Doumen Bridge, Majiao Sluice, and Lianshiwan Sluice, the model achieved short-term NSE values ranging from 0.74 to 0.93 and long-term NSE values from 0.51 to 0.82. In previous studies, Wang & Ge (2025) improved Finite Volume Community Ocean Model (FVCOM) using an artificial neural network and LSTM to simulate saltwater intrusion in the Changjiang Estuary with a temporal resolution of 10 min, achieving maximum $R ^ { 2 }$ values of 0.78 and 0.69, respectively. Tian et al. (2024) used LSTM and convolutional neural networks (CNNs) to predict daily hours exceeding the chloride threshold in the Modaomen Estuary of the Pearl River Delta. Their results showed that LSTM yielded the highest $R ^ { 2 }$ of 0.89 for a 1-day lead time, while CNN performed better at 2- and 3-day lead times, with $R ^ { 2 }$ values of 0.73 and 0.68, respectively. Weng et al. (2024) employed a temporal clustering method to predict saltwater intrusion in the Pearl River Delta with a 24-h lead time, achieving a maximum precision of 0.75. Wullems et al. (2023) used LSTM to predict daily chloride concentrations in the Rhine–Meuse Delta, with NSE values of 0.9 and 0.7 for 1- and 7-day lead times, respectively. Lu et al. (2021) applied ensemble prediction to predict the number of chloride exceedance days over a 1-month lead time, with a maximum NSE of 0.78. Lin et al. (2019) employed an integrated Bayesian model averaging approach to predict daily chloride levels in the Pearl River Delta, achieving a maximum NSE of 0.79. Tran et al. (2022) used an LSTM model to predict saltwater intrusion in the Mekong Delta, achieving an NSE of 0.821 at the weekly scale. Abdullah et al. (2016) applied longitudinal and vertical salinity measurements to predict the extent of saltwater intrusion in the Shatt al-Arab River, with an evaluation NSE of 0.75. Bertels et al. (2024) employed efficient water quality prediction methods and LSTM models to predict saltwater intrusion in the Campine Canals, obtaining NSE values ranging from 0.74 to 0.83. In summary, the LMDAR model proves to be a powerful tool for long-term prediction of hours exceeding the chloride threshold. 

The LMDAR model outperforms the DAR, LSTM, and GRU models in long-term predictions of hours exceeding the chloride threshold. It also demonstrates robust short-term predictive performance, comparable to LSTM and GRU, while surpassing the DAR model. Its predictions remain closely aligned with the observed data, especially in shorter lead times, suggesting a high degree of reliability in short-term prediction. Even as the prediction period lengthens, the LMDAR model maintains reasonable accuracy, though its predictions become smoother when capturing sharp transitions. The DAR model, while performing adequately at shorter lead times, shows a sharp decline in accuracy as the prediction period extends. This suggests that the DAR model lacks the complexity or necessary memory mechanisms to adequately model the long-term dependencies present in the data. Its frequent lag and poor peak prediction indicate that it fails to 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/57b07853c98156b323b23973004aa3d3141fb0240f6679466655fdf9fde0702e.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/9ea8628dc86fec7aa68719449649f42693756c3bb028c4d59cc38462c4030f54.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/a136db7c-c6d4-4e6e-89aa-dc99caf634d4/8a63d2230f855e245eb452270f21df42c64875f9d2a1925b87e115678278e683.jpg)



Figure 8 | Performance evaluation of LMDAR, DAR, LSTM, and GRU models at Doumen Bridge, Majiao Sluice, and Lianshiwan Sluice (corresponding to a, b, and c, respectively) for five lead times (1, 3, 7, 15, and 30 days). The variable types and ranges represented by the circles are consistent with the labels on the color bars. The size of each circle indicates the absolute value of the corresponding variable.


account for the complex temporal patterns in the chloride exceedance series. LSTM and GRU perform well in short-term predictions. However, due to the risk of error accumulation inherent in rolling predictions, their performance deteriorates in long-term predictions, with particular difficulty in accurately capturing peak occurrences. As lead times increase, the predictive accuracy of all models declines. This decline is constrained by the limited information input of the model, as it relies solely on the characteristics of the saltwater intrusion time series itself. Despite this challenge, the LMDAR model still maintains relatively low errors (as indicated by low MAE values) when the lead time extends to 30 days. Meanwhile, the NSE values ranging from 0.51 to 0.71 across the four example stations demonstrate the robustness of the model in providing 

reliable prediction results. In addition, as a statistical model, LMDAR has far fewer parameters than deep learning models and does not rely on complex network structures or extensive hyperparameter tuning. The training process of LMDAR primarily depends on the analytical expressions of the conditional mean and conditional variance, with relatively low computational demand. The model parameters can be efficiently estimated using maximum likelihood estimation without the need for large-scale iterative training. Therefore, the LMDAR model can run efficiently on standard computing platforms and is well-suited for real-time prediction and rapid deployment. In contrast, deep learning models typically require larger datasets, longer training times, and higher computational resources (such as Graphics Processing Units (GPU)). 

Although the LMDAR model proposed in this study exhibits clear advantages in long-term prediction, several limitations remain. As the lead time increases, the model’s ability to capture abrupt changes diminishes, resulting in smoother predicted time series. Additionally, the LMDAR model relies solely on the long memory of the target series and cannot incorporate information from external sequences. In future work, we plan to couple the LMDAR model with machine learning approaches (such as random forest) to integrate influential factors related to saltwater intrusion, thereby enriching the input features and enhancing the model’s mapping capability. Furthermore, we aim to characterize and encode the periodicity of saltwater intrusion to further improve the model’s accuracy in long-term prediction. 

# CONCLUSIONS

To address the challenge of long-term predictions of saltwater intrusion, this study developed an LMDAR model based on the fractional differencing method. By analyzing the characteristics of the daily hours exceeding the chloride threshold and utilizing fractional differencing to capture the series’s long memory, the LMDAR model enables both short-term and long-term predictions of hours exceeding the chloride threshold at daily scales, with lead times of 1, 3, 7, 15, and 30 days. Dachongkou Sluice was selected as the primary station for implementing and discussing the model, while Doumen Bridge, Majiao Sluice, and Lianshiwan Sluice were used to validate the model’s general applicability. The performance of the LMDAR model was compared with that of DAR, LSTM, and GRU models using evaluation metrics such as NSE, MAE, Pbias, correlation coefficient (R) and root mean square error (RMSE) (see Supplementary Material S2). The main conclusions are as follows: 

(1) The daily hours exceeding the chloride threshold exhibit long memory and is non-stationary. While both integer differencing and fractional differencing can stabilize the series, integer differencing removes the long memory information of the time series during stabilization, whereas fractional differencing minimizes data loss. 

(2) The model’s order and lead time both affect the prediction results. At Dachongkou Sluice, when the model order was ${ < } 8$ , significant fluctuations in prediction accuracy occurred, with even a reduction in accuracy observed. Once the model order reached 8, the fluctuations in NSE, MAE, and Pbias were within 0.04, 0.2, and $1 \%$ , respectively. As lead times increased, prediction accuracy showed a marked decline. In short-term predictions, the NSE ranged from 0.929 to 0.932, and the MAE from 1.15 to 1.20. When the lead time was extended to 30 days, the NSE decreased to a range of 0.500 to 0.735, and the MAE increased to a range of 2.57–3.98. 

(3) The LMDAR model demonstrated superior performance and broad applicability. In short-term predictions, the accuracy of LMDAR, LSTM, and GRU models is similar. The LMDAR model accurately captured the timing of observed peaks and troughs, providing predictions close to actual values, with NSE values above 0.73 at all four stations, reaching a maximum of 0.93, an improvement of over 0.25 compared with the DAR model. In long-term predictions, the LMDAR model was able to interpret sequence trends and provide reasonable predictions, with NSE values above 0.51 at all four stations, reaching a maximum of 0.82. Compared with the DAR, the LMDAR improves the NSE by 0.16–0.53. In comparison with the LSTM and GRU, the LMDAR demonstrates an NSE improvement of 0.04–0.27. 

These findings suggest that the LMDAR model is an effective tool for predicting hours exceeding the chloride threshold, offering strong short-term performance and reasonable long-term predictive capabilities. 

# ACKNOWLEDGEMENTS

This study is financially supported by the Projects of Guangdong Basic and Applied Basic Research Foundation (2023B1515040028) and Guangdong Provincial Bureau of Hydrology (4400012023-10716). 

# AUTHOR CONTRIBUTIONS

All authors contributed to the study conception and design. Material preparation, data collection, and analysis were performed by K.L., S.W., and T.L. The first draft of the manuscript was written by K.L., and all authors commented on previous versions of the manuscript. All authors read and approved the final manuscript. 

# DATA AVAILABILITY STATEMENT

Data cannot be made publicly available; readers should contact the corresponding author for details. 

# CONFLICT OF INTEREST

The authors declare there is no conflict. 

# REFERENCES



Abdullah, A. D., Gisen, J. I. A., van der Zaag, P., Savenije, H. H. G., Karim, U. F. A., Masih, I. & Popescu, I. (2016) Predicting the salt water intrusion in the Shatt al-Arab estuary using an analytical approach, Hydrology and Earth System Sciences, 20 (10), 4031–4042. https:// doi.org/10.5194/hess-20-4031-2016. 





Agoubi, B. (2021) A review: saltwater intrusion in North Africa’s coastal areas – current state and future challenges, Environmental Science and Pollution Research, 28, 17029–17043. https://doi.org/10.1007/s11356-021-12741-z. 





Aminvash, E., Kalateh, F., Daneshfaraz, R. & Abraham, J. (2024) Investigation of the performance of soft computing methods in the hydraulic evaluation of the slot fishway on the inclined drop, Journal of Hydraulic Structures, 10 (1), 46–65. https://doi.org/10.22055/jhs.2024. 45673.1278. 





Anil, A. K. P. & Singh, U. K. (2023) An optimal solution to the overfitting and underfitting problem of healthcare machine learning models, Journal of Systems Engineering and Information Technology, 2 (2), 77–84. https://doi.org/10.29207/joseit.v2i2.5460. 





Bertels, D., Breugelmans, L. & Willems, P. (2024) Real-time integrated water availability – salt intrusion modelling and management during droughts, Journal of Hydrology, 642, 131894. https://doi.org/10.1016/j.jhydrol.2024.131894. 





Chai, T. & Draxler, R. R. (2014) Root mean square error (RMSE) or mean absolute error (MAE), Geoscientific Model Development, 7 (1), 1525–1534. https://doi.org/10.5194/gmd-7-1247-2014. 





Cho, K., Van Merriënboer, B., Gulcehre, C., Bahdanau, D., Bougares, F., Schwenk, H. & Bengio, Y. (2014) Learning phrase representations using RNN encoder-decoder for statistical machine translation, arXiv preprint arXiv:1406.1078. https://doi.org/10.48550/ arXiv.1406.1078. 





Daneshfaraz, R., Aminvash, E., Ghaderi, A., Abraham, J. & Bagherzadeh, M. (2021a) SVM performance for predicting the effect of horizontal screen diameters on the hydraulic parameters of a vertical drop, Applied Sciences, 11 (9), 4238. https://doi.org/10.3390/app11094238. 





Daneshfaraz, R., Aminvash, E., Mirzaee, R. & Abraham, J. (2021b) Predicting the energy dissipation of a rough sudden expansion rectangular stilling basins using the SVM algorithm, Journal of Applied Research in Water and Wastewater, 8 (2), 98–106. https://doi.org/10.22126/ arww.2021.5886.1195. 





Faal, F., Ghafouri, H. R. & Ashrafi, S. M. (2022) Monitoring and predicting saltwater intrusion via temporal aquifer vulnerability maps and surrogate models, Water Resources Management, 36 (3), 785–801. https://doi.org/10.1007/s11269-021-02970-9. 





Ghosh, B. & Bouri, E. (2022) Long memory and fractality in the universe of volatility indices, Complexity, 2022 (1), 6728432. https://doi.org/ 10.1155/2022/6728432. 





Gong, W., Maa, J. P.-Y., Hong, B. & Shen, J. (2014) Salt transport during a dry season in the Modaomen Estuary, Pearl River Delta, China, Ocean & Coastal Management, 100, 139–150. https://doi.org/10.1016/j.ocecoaman.2014.03.024. 





Gong, W., Chen, Y., Zhang, H. & Chen, Z. (2018) Effects of wave–current interaction on salt intrusion during a typhoon event in a highly stratified estuary, Estuaries and Coasts, 41 (7), 1904–1923. https://doi.org/10.1007/s12237-018-0393-8. 





Guerra-Chanis, G. E., Laurel-Castillo, J. A., Schettini, C. A. F., Kakoulaki, G., Souza, A. J. & Valle-Levinson, A. (2022) Saltwater intrusion in estuaries with different dynamic depths, Regional Studies in Marine Science, 51, 102186. https://doi.org/10.1016/j.rsma.2022.102186. 





Gupta, H. V., Sorooshian, S. & Yapo, P. O. (1999) Status of automatic calibration for hydrologic models: comparison with multilevel expert calibration, Journal of Hydrologic Engineering, 4 (2), 135–143. https://doi.org/10.1061/(ASCE)1084-0699(1999)4:2(135). 





Gupta, H. V., Kling, H., Yilmaz, K. K. & Martinez, G. F. (2009) Decomposition of the mean squared error and NSE performance criteria: implications for improving hydrological modelling, Journal of Hydrology, 377 (1–2), 80–91. https://doi.org/10.1016/j.jhydrol.2009.08. 003. 





Hansen, A. L. (2021) Modeling persistent interest rates with double-autoregressive processes, Journal of Banking & Finance, 133, 106302. https://doi.org/10.1016/j.jbankfin.2021.106302. 





Hoai, P. N., Quoc, P. B. & Thanh Thai, T. (2022) Apply machine learning to predict saltwater intrusion in the Ham Luong River, Ben Tre Province, VNU Journal of Science: Earth and Environmental Sciences, 38, 3. https://doi.org/10.25073/2588-1094/vnuees.4852. 





Hochreiter, S. & Schmidhuber, J. (1997) Long short-term memory, Neural Computation, 9 (8), 1735–1780. https://doi.org/10.1007/978-3- 642-24797-2_4. 





Hu, J., Liu, B. & Peng, S. (2019) Forecasting salinity time series using RF and ELM approaches coupled with decomposition techniques, Stochastic Environmental Research and Risk Assessment, 33, 1117–1135. https://doi.org/10.1007/s00477-019-01691-1. 





Hurst, H. E. (1951) Long-term storage capacity of reservoirs, Transactions of the American Society of Civil Engineers, 116 (1), 770–799. https://doi.org/10.1061/TACEAT.0006518. 





Jain, S. K. & Sudheer, K. P. (2008) Fitting of hydrologic models: a close look at the Nash–Sutcliffe index, Journal of Hydrologic Engineering, 13 (10), 981–986. https://doi.org/10.1061/(ASCE)1084-0699(2008)13:10(981). 





Krause, P., Boyle, D. P. & Bäse, F. (2005) Comparison of different efficiency criteria for hydrological model assessment, Advances in Geosciences, 5, 89–97. https://doi.org/10.5194/adgeo-5-89-2005. 





Kwiatkowski, D., Phillips, P. C. B., Schmidt, P. & Shin, Y. (1992) Testing the null hypothesis of stationarity against the alternative of a unit root: how sure are we that economic time series have a unit root? Journal of Econometrics, 54 (1), 159–178. https://doi.org/10.1016/ 0304-4076(92)90104-Y. 





Lal, A. & Datta, B. (2018) Development and implementation of support vector machine regression surrogate models for predicting groundwater pumping-induced saltwater intrusion into coastal aquifers, Water Resources Management, 32, 2405–2419. https://doi.org/ 10.1007/s11269-018-1936-2. 





Lin, K., Lin, Y., Xu, Y., Chen, X., Chen, L. & Singh, V. P. (2017) Inter- and intra-annual environmental flow alteration and its implication in the Pearl River Delta, South China, Journal of Hydro-Environment Research, 15, 27–40. https://doi.org/10.1016/j.jher.2017.01.002. 





Lin, K., Lu, P., Xu, C.-Y., Yu, X., Lan, T. & Chen, X. (2019) Modeling saltwater intrusion using an integrated Bayesian model averaging method in the Pearl River Delta, Journal of Hydroinformatics, 21 (6), 1147–1162. https://doi.org/10.2166/hydro.2019.073. 





Ling, S. & Li, D. (2008) Asymptotic inference for a nonstationary double AR (1) model, Biometrika, 95 (1), 257–263. https://doi.org/10.1093/ biomet/asm084. 





Liu, W.-C. & Liu, H.-M. (2014) Assessing the impacts of sea level rise on salinity intrusion and transport time scales in a tidal estuary, Taiwan, Water, 6, 324–344. https://doi.org/10.3390/w6020324. 





Lu, P., Lin, K., Xu, C.-Y., Lan, T., Liu, Z. & He, Y. (2021) An integrated framework of input determination for ensemble forecasts of monthly estuarine saltwater intrusion, Journal of Hydrology, 598, 126225. https://doi.org/10.1016/j.jhydrol.2021.126225. 





Luo, X.-L., Zeng, E. Y., Ji, R.-Y. & Wang, C.-P. (2007) Effects of in-channel sand excavation on the hydrology of the Pearl River Delta, China, Journal of Hydrology, 343 (3–4), 230–239. https://doi.org/10.1016/j.jhydrol.2007.06.019. 





Makridakis, S., Spiliotis, E., Assimakopoulos, V., Semenoglou, A.-A., Mulder, G. & Nikolopoulos, K. (2023) Statistical, machine learning and deep learning forecasting methods: comparisons and ways forward, Journal of the Operational Research Society, 74 (3), 840–859. https:// doi.org/10.1080/01605682.2022.2118629. 





Mehdizadeh, S., Fathian, F. & Adamowski, J. F. (2019) Hybrid artificial intelligence-time series models for monthly streamflow modeling, Applied Soft Computing, 80, 873–887. https://doi.org/10.1016/j.asoc.2019.03.046. 





Montanari, A., Rosso, R. & Taqqu, M. S. (1997) Fractionally differenced ARIMA models applied to hydrologic time series: identification, estimation, and simulation, Water Resources Research, 33 (5), 1035–1044. https://doi.org/10.1029/97WR00043. 





Myronidis, D., Ioannou, K., Fotakis, D. & Dörflinger, G. (2018) Streamflow and hydrological drought trend analysis and forecasting in Cyprus, Water Resources Management, 32, 1759–1776. https://doi.org/10.1007/s11269-018-1902-z. 





O’Connell, P. E., Koutsoyiannis, D., Lins, H. F., Markonis, Y., Montanari, A. & Cohn, T. (2016) The scientific legacy of Harold Edwin Hurst (1880–1978), Hydrological Sciences Journal, 61 (9), 1571–1590. https://doi.org/10.1080/02626667.2015.1125998. 





Papacharalampous, G. & Tyralis, H. (2020) Hydrological time series forecasting using simple combinations: big data testing and investigations on one-year ahead river flow predictability, Journal of Hydrology, 590, 125205. https://doi.org/10.1016/j.jhydrol.2020. 125205. 





Roy, D. K. & Datta, B. (2020) Saltwater intrusion prediction in coastal aquifers utilizing a weighted-average heterogeneous ensemble of prediction models based on Dempster-Shafer theory of evidence, Hydrological Sciences Journal, 65 (9), 1555–1567. https://doi.org/10. 1080/02626667.2020.1749764. 





Roy, D. K., Paul, C. R., Munmun, T. H. & Datta, B. (2024) An automatic model selection-based machine learning approach to predict seawater intrusion into coastal aquifers, Environmental Earth Sciences, 83 (9), 287. https://doi.org/10.1007/s12665-024-11589-z. 





Tian, Q., Gao, H., Tian, Y., Wang, Q., Guo, L. & Chai, Q. (2024) Attribution analysis and forecast of salinity intrusion in the Modaomen estuary of the Pearl River Delta, Frontiers in Marine Science, 11, 1407690. https://doi.org/10.3389/fmars.2024.1407690. 





Tran, T. T., Pham, N. H., Pham, Q. B., Pham, T. L., Ngo, X. Q., Nguyen, D. L., Nguyen, P. N. & Veettil, B. K. (2022) Performances of different machine learning algorithms for predicting saltwater intrusion in the Vietnamese Mekong Delta using limited input data: a study from Ham Luong River, Water Resources, 49 (3), 391–401. https://doi.org/10.1134/S0097807822030198. 





Wang, N. & Ge, J. (2025) Predictions of saltwater intrusion in the Changjiang Estuary: integrating machine learning methods with FVCOM, Journal of Hydrology, 653, 132739. https://doi.org/10.1016/j.jhydrol.2025.132739. 





Wang, M. & Liu, J.-C. (2019) Bayesian semiparametric double autoregressive modeling, Mathematical Problems in Engineering, 2019 (1), 4267532. https://doi.org/10.1155/2019/4267532. 





Wang, W.-c., Chau, K.-w., Qiu, L. & Chen, Y.-b. (2015) Improving forecasting accuracy of medium and long-term runoff using artificial neural network based on EEMD decomposition, Environmental Research, 139, 46–54. https://doi.org/10.1016/j.envres.2015.02.002. 





Weng, P., Tian, Y., Zhou, H., Zheng, Y. & Jiang, Y. (2024) Saltwater intrusion early warning in Pearl River Delta based on the temporal clustering method, Journal of Environmental Management, 349, 119443. https://doi.org/10.1016/j.jenvman.2023.119443. 





White Jr, E. E., Ury, E. A., Bernhardt, E. S. & Yang, X. (2022) Climate change driving widespread loss of coastal forested wetlands throughout the North American coastal plain, Ecosystems, 25 (4), 812–827. https://doi.org/10.1007/s10021-021-00686-w. 





Wullems, B. J. M., Brauer, C. C., Baart, F. & Weerts, A. H. (2023) Forecasting estuarine salt intrusion in the Rhine–Meuse delta using an LSTM model, Hydrology and Earth System Sciences, 27 (20), 3823–3850. https://doi.org/10.5194/hess-27-3823-2023. 





Xu, Y., Zhang, W., Chen, X., Zheng, J., Chen, X. & Wu, H. (2015) Comparison of analytical solutions for salt intrusion applied to the Modaomen Estuary, Journal of Coastal Research, 31 (3), 735–741. https://doi.org/10.2112/JCOASTRES-D-14-00193.1. 





Xu, Y., Hu, C., Wu, Q., Jian, S., Li, Z., Chen, Y., Zhang, G., Zhang, Z. & Wang, S. (2022) Research on particle swarm optimization in LSTM neural networks for rainfall-runoff simulation, Journal of Hydrology, 608, 127553. https://doi.org/10.1016/j.jhydrol.2022.127553. 





Yan, B., Mu, R., Guo, J., Liu, Y., Tang, J. & Wang, H. (2022) Flood risk analysis of reservoirs based on full-series ARIMA model under climate change, Journal of Hydrology, 610, 127979. https://doi.org/10.1016/j.jhydrol.2022.127979. 





Yin, H., Wang, F., Zhang, X., Zhang, Y., Chen, J., Xia, R. & Jin, J. (2022) Rainfall-runoff modeling using long short-term memory based stepsequence framework, Journal of Hydrology, 610, 127901. https://doi.org/10.1016/j.jhydrol.2022.127901. 





Yin, J., Huang, Y., Lu, C. & Liu, Z. (2024) Uncertainty-based saltwater intrusion prediction using integrated Bayesian machine learning modeling (IBMLM) in a deep aquifer, Journal of Environmental Management, 354, 120252. https://doi.org/10.1016/j.jenvman.2024. 120252. 





Yoon, H., Kim, Y., Ha, K., Lee, S.-H. & Kim, G.-P. (2017) Comparative evaluation of ANN-and SVM-time series models for predicting freshwater-saltwater interface fluctuations, Water, 9 (5), 323. https://doi.org/10.3390/w9050323. 





Yu, X., Yang, J., Graf, T., Koneshloo, M., O’Neal, M. A. & Michael, H. A. (2016) Impact of topography on groundwater salinization due to ocean surge inundation, Water Resources Research, 52 (8), 5794–5812. https://doi.org/10.1002/2016WR018814. 





Zhang, W., Feng, H., Zheng, J., Hoitink, A. J. F., Van Der Vegt, M., Zhu, Y. & Cai, H. (2013) Numerical simulation and analysis of saltwater intrusion lengths in the Pearl River Delta, China, Journal of Coastal Research, 29 (2), 372–382. https://doi.org/10.2112/JCOASTRES-D 12-00068.1. 





Zhou, M., Wu, C., Li, S., Wang, X. & Liu, Q. (2006) Geographical and economical setting of the Pearl River Estuary. In: Eric Wolanski (ed.) The Environment in Asia Pacific Harbours. Dordrecht, The Netherlands: Springer, pp. 113–125. 





Zhou, X., Yang, T., Shi, P., Yu, Z., Wang, X. & Li, Z. (2017) Prospective scenarios of the saltwater intrusion in an estuary under climate change context using Bayesian neural networks, Stochastic Environmental Research and Risk Assessment, 31, 981–991. https://doi.org/ 10.1007/s00477-017-1399-7. 





Zhou, F., Liu, B. & Duan, K. (2020) Coupling wavelet transform and artificial neural network for forecasting estuarine salinity, Journal of Hydrology, 588, 125127. https://doi.org/10.1016/j.jhydrol.2020.125127. 



First received 7 May 2025; accepted in revised form 10 August 2025. Available online 22 August 2025 