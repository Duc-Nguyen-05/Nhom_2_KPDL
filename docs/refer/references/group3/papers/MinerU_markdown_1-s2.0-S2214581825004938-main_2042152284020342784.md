# Machine learning-based prediction and classification of seawater intrusion in the hyper-arid coastal aquifer of Fujairah, UAE

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/647dc32b-98c5-4baa-9ece-145a01181d62/118b8f61610e862dc34fcb303988db1f1f8fba7afa3432fb3cc2ed29ba4181f9.jpg)


Assaad Kassem a,b,* , Ahmed Sefelnasr a , Abdel Azim Ebraheem a , Luqman Ali c , Faisal Baig a , Mohsen Sherif a,b,* 

a Department of Civil and Environmental Engineering, College of Engineering, United Arab Emirates University, P.O. Box 15551, Al Ain, United Arab Emirates 

b National Water and Energy Center, United Arab Emirates University, P.O. Box 15551, Al Ain, United Arab Emirates 

c Emirates Center for Mobility Research, United Arab Emirates University, P.O. Box 15551, Al Ain, Abu Dhabi, United Arab Emirates 

# A R T I C L E I N F O

Keywords: 

Ensemble models 

Seawater intrusion 

Coastal aquifers 

UAE 

# A B S T R A C T

Study region: This study focuses on an unconfined coastal aquifer located in the Emirate of Fujairah, United Arab Emirates—a hyper-arid region where the coastal aquifer is vulnerable to seawater intrusion (SWI), posing a threat to groundwater quality. 

Study focus: Fifteen machine learning (ML) algorithms were evaluated to predict and classify total dissolved solids (TDS) as an indicator of SWI. The models were trained using six hydrogeological parameters: rainfall, hydraulic head, distance from the coastline, aquifer saturated thickness, hydraulic conductivity, and specific yield. Model performance was assessed for both prediction and classification tasks. LightGBM yielded the highest prediction accuracy $( \mathrm { R } ^ { 2 } = 0 . 9 5 7 4 )$ , followed by CatBoost $( \mathrm { R } ^ { 2 } = 0 . 9 5 6 5 )$ ) and XGBoost $( \mathrm { R } ^ { 2 } = 0 . 9 5 1 7 )$ . For classification, CatBoost and Gradient Boosting achieved the best performance with $9 7 . 6 \%$ accuracy and $\mathsf { A U C } = 0 . 9 9 8 6$ . The top-performing prediction models were utilized to derive empirical formulas for estimating groundwater TDS, informed by variable importance analysis of the six hydrogeological parameters. 

New hydrological insights for the region: Variable importance analysis highlighted hydraulic head and distance from the coast as key predictors of TDS, consistent with established SWI mechanisms. The study demonstrates that ML can be an effective alternative to traditional modeling approaches in data-limited environments, offering a robust SWI assessment. The developed empirical equations provide practical tools for local groundwater TDS estimation. Future work should address temporal dynamics and salinity vertical distribution patterns. 

# 1. Introduction

Coastal areas are the most densely populated zones, with density of 80 people per square km, that is double the average population density of the world (Prusty and Farooq, 2020). Cities located in coastal areas are highly dependent on groundwater (Panthi et al., 

2022). For example, $2 9 \%$ of the total US population get their potable water supply from groundwater (Dieter et al., 2018). Moreover, in Northern African arid areas, groundwater is the sole source for all water usages, whether agricultural, industrial, or domestic (Hamed et al., 2018). Moreover, the population of coastal cities is expected to increase substantially in the coming decades, resulting in greater demand for all water resources, including groundwater extracted from coastal aquifers (Neumann et al., 2015). Because of their direct hydraulic connection to the sea, coastal aquifers are susceptible to seawater intrusion (SWI). 

SWI is a natural phenomenon driven by the density difference between seawater and freshwater, causing seawater to migrate into freshwater aquifers (Sefelnasr and Sherif, 2014). Under natural equilibrium conditions, this process is limited, as the seaward flow of freshwater from coastal aquifers typically prevents seawater from advancing inland. Factors such as aquifer thickness, hydraulic gradient, and hydraulic properties (e.g., permeability and porosity) play a critical role in maintaining this balance (Sherif and Singh, 1999). However, when the equilibrium is disrupted due to factors like over-extraction of groundwater, reduced recharge, or rising sea levels, SWI can extend further inland, posing a significant threat to coastal groundwater supplies worldwide (Kassem et al., 2024b). SWI significantly elevates groundwater salinity, rendering it unsuitable for drinking and many other uses. Given the significant threat SWI poses to water supplies, particularly in coastal regions, it is crucial to effectively manage this phenomenon to protect aquifers and implement appropriate mitigation strategies. 

Conventional methods for modeling and managing SWI include hydrochemical analyses, environmental tracers, geophysical techniques, and numerical modeling (Ebraheem et al., 1997; Eissa et al.; 2016; Jasechko et al., 2020; Grima-Olmedo et al., 2023). While widely used, these methods face several limitations. For example, interpreting hydraulic head gradients is often complicated by salinity and density variations (Badaruddin et al., 2015). Geophysical techniques used for three-dimensional salinity mapping also require complex calibration to distinguish salinity signals from lithological and structural features (Cao et al., 2021). Numerical models such as MODFLOW, SEAWAT, or FEFLOW provide physically-based simulation of groundwater flow and solute transport, but they are data-intensive, time-consuming to calibrate, and demand advanced uncertainty analysis tools (BinMakhashen and Benaafi, 2024). 

A useful framework for comparing modeling strategies is the distinction between white-box and black-box approaches (Xu et al., 2017; Loyola-Gonzalez, 2019). White-box models (physically-based models) rely on physical laws and conceptual understanding of aquifer behavior, offering transparency but often face challenges in scalability due to high parameterization demands and data scarcity. In contrast, black-box models, particularly machine learning (ML) techniques, infer patterns directly from data without requiring prior knowledge of underlying processes (Roy and Datta, 2020). These models are well-suited for predicting time-dependent responses such as salinity or total dissolved solids (TDS), especially in settings with sparse or noisy monitoring data (Tas¸an et al., 2023). Building on this paradigm, our study evaluates deep learning models capable of capturing the nonlinear and dynamic behavior of coastal aquifers impacted by SWI. 

ML has gained recent attention for its applications in groundwater management and water quality assessment. Researchers have effectively utilized ML to predict and model the water quality index. For example, Kushwaha et al. (2023) employed metaheuristic algorithms to predict groundwater quality. Moreover, Huang et al. (2017), predicted the groundwater level using support vector machine. Furthermore, Bordbar et al. (2022) combined adaptive neuro-fuzzy inference system (ANFIS), support vector machine (SVM), and artificial neural network (ANN) techniques to develop an integrated supervised committee machine artificial intelligence (SCMAI) model for spatially predicting groundwater vulnerability to seawater intrusion. In addition, El Bilali et al. (2021) developed data-based model to predict chloride concentration and sodium adsorption ratio for assessing the behavior of SWI in managing groundwater quality in coastal aquafers. Another recent study by BinMakhashen and Benaafi (2024) employed an innovative machine learning framework that utilizes 13 physiochemical characteristics of groundwater to predict the SWI index. The ML algorithms applied include decision trees, ensemble methods (Random Forest and Gradient Boosting), support vector machines (SVMs), multilayer perceptron (MLP), and ridge regression. Additionally, this study examined the impact of the chloride parameter on model performance, given its strong correlation with the SWI index. Complementing these efforts, Roy et al. (2024) proposed an AutoML-based approach, optimized via the Asynchronous Successive Halving Algorithm (ASHA), to automatically select high-performing surrogate models for simulating SWI mechanisms, demonstrating high predictive accuracy and further supporting real-world groundwater management strategies. While these studies demonstrate the growing role of ML in SWI prediction, they often focus on individual models, single-task objectives, or limited performance comparisons. 

Building on these gaps, this study presents the first comprehensive analysis to systematically apply and compare fifteen (15) machine learning models for the prediction (regression) and classification of SWI using spatially and temporally distributed hydrogeological parameters. By employing a unique combination of hydro-geological parameters, the proposed approach effectively predicts total dissolved solids (TDS) being a reliable indicator of SWI. Advanced machine learning models are applied for Predicting continuous TDS values (mg/L) and categorizing groundwater into discrete salinity classes (freshwater, brackish, saltwater). These include aquifer intrinsic hydraulic properties including Hydraulic Conductivity (K), specific yield (Sy), and temporally variable parameters including saturated thickness, hydraulic head, precipitation, and TDS along with the distance from the sea for each well. The primary objective is to evaluate the performance of these models in a hyper-arid environment, leveraging this innovative parameter set to develop a robust, data-driven framework for SWI prediction, which is perfectly suited for both classification and prediction tasks. In addition, the feature importance depicted from the ML model runs allows the development of a linear relationship framework for the estimation of TDS through a simple linear relationship. The findings are expected to provide actionable insights for improving groundwater management practices in SWI vulnerable aquifers. 

# 2. Methodology

The analytical framework adopted in this study is illustrated in the flowchart (Fig. 1), which delineates the end-to-end workflow 

and provides the structural foundation for the detailed methodology presented in subsequent sections. The process initiates with data acquisition and pre-processing, encompassing both time series parameters: rainfall, hydraulic head, saturated thickness, and TDS and spatially distributed parameters: distance from the sea, hydraulic conductivity, and specific yield. These variables are integrated into unified feature vectors, forming a dataset of 14,212 observations with six features per record. Prior to model implementation, value 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/647dc32b-98c5-4baa-9ece-145a01181d62/8df28e745cfcfc5370b9199faa3849b6bd87b781e13da47e2d377c0b2e29018b.jpg)



Fig. 1. Overview of the methodological framework adopted in the study, illustrating the sequential workflow.


imputation, normalization, and feature scaling are applied to address missing data, standardize feature ranges, and prepare the data for analysis. 

The preprocessed dataset is then utilized to develop and evaluate a suite of machine learning models. A total of 15 algorithms are tested across two categories: 

• Prediction models aim to estimate TDS as a continuous variable. 

• Classification models categorize groundwater salinity into Freshwater, Brackish Water, or Saltwater. 

Model performance is evaluated using distinct sets of performance metrics. For prediction models, metrics include Mean Squared Error (MSE), Mean Absolute Error (MAE), and the Coefficient of Determination $( \mathbb { R } ^ { 2 } )$ . For classification models, performance is assessed using Accuracy, Precision, Recall, and F1 Score (all computed at both micro and macro levels), as well as the Area Under the Curve (AUC). 

# 2.1. Study area

The study area is situated mainly in the Emirate of Fujairah, located in the north-eastern part of the United Arab Emirates (Fig. 1). This region encompasses a network of groundwater monitoring wells distributed across the coastal zone of the emirate. The selected 16 wells are positioned in close proximity to the coastline, making them particularly susceptible to SWI. The geographical setting of the study area, where terrestrial and marine systems converge, highlights the critical need to manage the impact of SWI on groundwater quality and availability. 

The climate in Fujairah is hyper-arid (UNEP-WCMC, 2007), characterized by extreme heat and minimal rainfall during hot summers (May to September) and cooler, more comfortable winters (October to April). Rainfall is highly variable, particularly in mountainous areas, with annual precipitation ranging from 35 to $2 0 0 \ \mathrm { m m }$ in typical years but exceeding $5 0 0 \mathrm { m m }$ in wet periods such as 2023–2024 causing a major retreat of SWI in the study area for the first time in the last thirty years. Seasonal rainfall plays a crucial role in recharging the Quaternary aquifer, with surface runoff infiltrating wadi gravels and fractured rocks. Flash floods and runoff events significantly contribute to aquifer recharge, supported by infrastructure like dams, which prevent flooding and enhance groundwater replenishment. 

The Fujairah Emirate is dominated by the Hajar Mountains, a prominent mountain range extending along the coastline from Musandam in the north to the southern tip of the Arabian Peninsula. These mountains, formed by significant tectonic activity, are primarily composed of uplifted and folded sedimentary rocks. Intersected by numerous wadis, the region exhibits a rugged topography that influences local hydrology, including surface runoff and groundwater recharge dynamics. The study area is primarily located near the coastal zone, where the transition from mountainous terrain to low-lying coastal plains shapes the hydrological and geological characteristics critical for groundwater studies. 

The study area is characterized by a complex geological composition, with the Quaternary aquifer serving as the primary groundwater resource. This aquifer consists predominantly of wadi gravels, including recent, young, and old deposits that vary in consolidation and hydraulic conductivity. The gravels are highly permeable at shallow depths, facilitating significant groundwater recharge, particularly near active wadis. These deposits overlie fractured bedrock, including the Semail ophiolite suite, which is intersected by deeply incised wadis and serves as a secondary conduit for water transport from the Oman Mountains to the coastal lowlands. Hydraulic properties of the Quaternary aquifer indicate high variability, with conductivity ranging from 6 to over $3 0 \mathrm { m }$ per day in unconsolidated and coastal gravels, respectively. 

# 2.2. Data acquisition and model parameters

Data for this study was acquired from the National Water and Energy Center of the United Arab Emirates database for the years 2019–2023, covering temporally variable parameters such as groundwater TDS (mg/l), hydraulic head (m asl), saturated thickness (m), and precipitation (mm). Amounting for 14,212 data points, the data is spanning a variety of seasonal and climatic conditions, were normalized to a daily frequency to ensure consistency. The dataset was randomly split into $8 0 ~ \%$ training (11,370 samples) and $2 0 \%$ testing (2842 samples) using stratified sampling to maintain proportional representation of each TDS category across both sets. The spatial distribution of intrinsic hydraulic parameters—hydraulic conductivity (K, m/day) and specific yield (Sy)—was sourced from an existing study that conducted numerical modeling on the same study area (Sherif et al., 2012). The distance from the sea (km) was estimated manually through geospatial analysis. A comprehensive preprocessing pipeline addresses critical data quality challenges through systematic missing value imputation, robust data normalization techniques, and feature scaling to ensure fair model comparison. 

Hydraulic head and saturated thickness are critical indicators of aquifer recharge and discharge. Hydraulic head represents the potential energy within the groundwater system, influencing flow and mixing, while saturated thickness reflects the active waterbearing portion, for instance thicker zones are in hydraulic connection with the sea are more prone to SWI (Sherif and Singh, 1999). Intrinsic parameters (K and Sy) define the ability of the aquifer to transmit and store water, with higher values reducing the susceptibility to SWI under a constant seaward hydraulic gradient (Werner et al., 2013). 

As the dependent variable, TDS is a key measure of groundwater salinity and is strongly correlated with SWI (Kassem et al., 2024a, 2025), making it essential for delineating salinity intrusion and assessing its impact on groundwater quality. By integrating these parameters, the ML models effectively capture the static aspects of the aquifer system, providing a robust tool for predicting TDS levels 

as an indicator of SWI spatial extent. 

# 2.3. Machine learning modeling approaches

In the proposed work, a total of 15 ML models were implemented to predict TDS, utilizing the hydro-geological parameters as input features. The applications (whether for classification or prediction) and models equations are summarized in the supplementary material (Table S1). These models, which include both classification and prediction techniques, were applied depending on the nature of the task and the type of data. The models used in classification are designed to classify TDS categories i.e. freshwater, brackish water, seawater. On the other hand, prediction models are used to predict continuous variables, the concentration of TDS. Some models are versatile and can be used for both classification and prediction tasks when appropriate. Details of the tuning process and parameter selection rationale are provided in the supplementary materials. 

Suitability of these models varies based on the nature of the data and the problem at hand. For instance, Linear Regression is best for modeling linear relationships but struggles with non-linear dependencies. On the other hand, models like XGBoost, CatBoost, and LightGBM are more suited for complex, non-linear datasets with large or high-dimensional data. SVR is effective for prediction tasks in high-dimensional, non-linear data, while models like Decision Trees are suitable for smaller datasets and are more intuitive. Models such as LSTM and DNN, which are based on neural networks, are especially suited for sequential or highly complex data. 

The first regressive stage focused on predicting TDS values by integrating relevant hydro-geological parameters. This phase also involved evaluating the accuracy of the predictive models to ensure reliable forecasting of TDS. Furthermore, the parameter importance/weights determined by the ML models are subsequently used to derive an empirical formula, aiming to estimate TDS through a simplified linear equation. 

The classification stage utilizing ML models employed to predict TDS categorized concentrations, was done through the classifi cation into three categories based on TDS levels. Freshwater is defined as having a TDS concentration less than or equal to $1 0 0 0 ~ \mathrm { { m g / L } }$ , brackish water is classified when TDS falls between 1000 and $1 0 , 0 0 0 \ \mathrm { m g / L } ,$ , and saltwater is identified when TDS exceeds 10,000 mg/ L. this classification is adopted in accordance with the USGS (Barlow, 2003), other subclassified classifications are also available however the selected is deemed sufficient for the proposed scope. Classification of TDS is effective in supporting decision-makers, water resource management, and determining suitability for various applications. Furthermore, they often require less computa tional power compared to regressive models, while still providing a good indication. 

The set of input features and corresponding output variables used for both prediction and classification tasks is outlined in Table 1. All models were trained using six hydrogeological parameters that capture spatial and temporal variability in aquifer behavior. For prediction/regression models, the output is TDS as a continuous variable, while classification models categorize groundwater salinity into freshwater, brackish, or saltwater based on TDS thresholds. 

# 2.4. Models performance

# 2.4.1. Prediction models performance metrics

The objective functions used to evaluate the performance of prediction models in predicting TDS include Mean Squared Error (MSE), Mean Absolute Error (MAE), and the coefficient of determination $( \mathbb { R } ^ { 2 } )$ , Train Score, and Test Score (Table 2). MSE quantifies the average squared differences between the observed and predicted TDS values, heavily penalizing larger errors to highlight significant deviations in predictions. MAE measures the average magnitude of errors, offering an intuitive and robust assessment of accuracy while being less sensitive to outliers compared to MSE. The $\mathrm { R } ^ { 2 }$ metric evaluates the proportion of variance in TDS data that the model explains, with higher values indicating a better representation of the underlying relationships. Train Score reflects the $\mathrm { R } ^ { 2 }$ value on the training dataset, showing how well the model fits the observed data, while Test Score provides the $\mathrm { R } ^ { 2 }$ value on the test dataset, demonstrating the model generalization capability to unseen data. These metrics provide a comprehensive evaluation of model accuracy and reliability in predicting TDS levels across both training and testing datasets. 

# 2.5. Classification models performance metrics

The performance of the classification models in the proposed study is assessed using a range of evaluation metrics, including accuracy, precision (both micro and macro), recall (both micro and macro), F1 scores (both micro and macro), and the area under the 


Table 1



Summary of input features and target outputs used in the machine learning models.


<table><tr><td>Model Type</td><td>Input Features</td><td>Output</td><td>Output Type</td></tr><tr><td rowspan="3">Prediction</td><td>·Distance from sea (m)</td><td>Total Dissolved Solids (TDS, mg/L)</td><td>Continuous</td></tr><tr><td>·Hydraulic conductivity, K (m/day)</td><td>Salinity Class:</td><td></td></tr><tr><td>·Specific yield, Sy (-)</td><td>Freshwater (TDS &lt; 1000 mg/L)</td><td></td></tr><tr><td rowspan="3">Classification</td><td>·Hydraulic head (m)</td><td>Brackish (1000–10,000 mg/L)</td><td>Categorical (3 classes)</td></tr><tr><td>·Saturated thickness (m)</td><td>Saltwater (&gt; 10,000 mg/L)</td><td></td></tr><tr><td>·Precipitation (mm/day)</td><td></td><td></td></tr></table>


Table 2 Objective Functions for Evaluating Regressive Model Performance.


<table><tr><td>Objective function</td><td>Reference</td><td>Formula</td><td>Ideal Value</td></tr><tr><td>Mean Squared Error (MSE)</td><td>(Schluchter, 2005)</td><td>MSE = 1/n ∑i=1n (yi - ŷi)2</td><td>0</td></tr><tr><td>Mean Absolute Error (MAE)</td><td>(Hodson, 2022)</td><td>MAE = 1/n ∑i=1n |yi - ŷi|</td><td>0</td></tr><tr><td>Coefficient of Determination (R2)</td><td>(Ozer, 1985)</td><td>R2 = 1 - ∑i=1n (yi - ŷi)2/ ∑i=1n (yi - ŷi)2</td><td>1 (Perfect fit)</td></tr></table>


n: The total number of data points in the dataset. 



yi: The actual observed value of the target variable for the i-th data point. 



$\widehat { \boldsymbol { y } } _ { i }$ : The predicted value of the target variable for the i-th data point, as estimated by the model. 



yi: The mean (average) of the observed target variable values. 


curve (AUC). The definition, governing formula, and importance of metric is discussed in Table 3. These metrics collectively provide a comprehensive understanding of model performance across different perspectives, such as overall correctness, the balance between precision and recall, and the ability to distinguish between classes. By applying these metrics, the reliability of each classification model is systematically assessed, ensuring a thorough evaluation of their predictive capabilities. 

# 3. Results and discussion

# 3.1. Descriptive statistics and correlation analysis

The descriptive statistics for the hydrogeological parameters are enclosed in the boxplots presented in Fig. 2. The dataset reveals significant variability across the parameters. Distance from Sea ranges from $0 . 5 6 \mathrm { k m }$ to $6 . 5 \mathrm { k m }$ , with a mean of $3 . 0 4 \mathrm { k m }$ , indicating a concentration of wells near the coast. Hydraulic Head varies from 0 to 40.5, with a mean of 6.36, showing fluctuations in the water table. Precipitation has a wide range $\mathrm { ( 0 { - } 2 2 0 . 9 0 m m ) }$ ) with a mean of $1 4 . 4 4 \mathrm { m m }$ , reflecting high temporal variability. Saturated Thickness varies from $5 \mathrm { m }$ to $8 4 . 6 6 \mathrm { ~ m ~ }$ , with a mean of $3 0 . 2 2 \mathrm { m }$ . 

K ranges from 6.85 to 191.58 m/day, with a mean of 30.23 m/day, showing diverse aquifer transmissivity. Sy varies from 1.06 to 23.06, with a high mean, indicating varied water storage capacities. TDS exhibits a large range $( 5 1 0 { - } 5 3 , 9 8 4 . 6 8 \ \mathrm { m g / L ) }$ and a high mean of $8 6 1 3 . 5 1 \mathrm { m g / L }$ , suggesting considerable salinity variation. Overall, the data highlights a heterogeneous groundwater system with complex dynamics influenced by both spatial and temporal factors. 

The correlation analysis reveals key relationships between hydrogeological parameters (Fig. 3). Distance from the Sea shows a moderate positive correlation with (K, 0.51) and (Sy, 0.29), suggesting better aquifer properties inland due to reduced salinity intrusion. However, it has a weak negative correlation with saturated thickness (-0.27), implying that aquifers tend to be thicker closer 


Table 3 Performance Indexes for Classification Models.


<table><tr><td>Metric</td><td>Definition</td><td>Formula</td><td>Importance</td></tr><tr><td rowspan="2">Accuracy</td><td rowspan="2">Proportion of correctly classified instances out of the total instances.</td><td>TP+TN</td><td rowspan="2">Useful for balanced datasets, providing an overall view of model performance.</td></tr><tr><td>TP+TN+FP+FN</td></tr><tr><td rowspan="2">Precision (Micro)</td><td rowspan="2">Measures the proportion of true positives out of all predicted positives, considering all classes globally.</td><td>ΣTP</td><td rowspan="2">Important when minimizing false positives is critical (e.g., medical diagnosis).</td></tr><tr><td>Σ(Tp+FP)</td></tr><tr><td rowspan="2">Precision (Macro)</td><td rowspan="2">Averages the precision of each class equally, regardless of class size.</td><td>1/∑i=1c TPi/C</td><td rowspan="2">Useful for imbalanced datasets, giving equal weight to all classes.</td></tr><tr><td>1/∑i=1TPi+FPi</td></tr><tr><td rowspan="2">Recall (Micro)</td><td rowspan="2">Measures the proportion of true positives out of all actual positives globally.</td><td>ΣTP/Σ(TP+FN)</td><td>Important when minimizing false negatives is critical (e.g., fraud detection).</td></tr><tr><td>1/∑i=1c TPi/C</td><td>Balances performance across all classes in imbalanced datasets.</td></tr><tr><td>Recall (Macro)</td><td>Averages the recall values of each class equally.</td><td rowspan="2">2.Micro Precision.Micro Recall/ Macro Precision+Recall</td><td rowspan="2">Combines precision and recall for a global evaluation of the model.</td></tr><tr><td>F1 Score (Micro)</td><td>Harmonic mean of precision and recall, treating all instances equally.</td></tr><tr><td>F1 Score (Macro)</td><td>Harmonic mean of precision and recall for each class, averaged equally across all classes.</td><td>Macro F1 = 1/Σi=12precisioni+Recalli/C</td><td>Evaluates balance between precision and recall across classes in imbalanced datasets.</td></tr><tr><td>AUC (Area Under Curve)</td><td>Measures the ability of the model to distinguish between classes by evaluating the trade-off between true positive and false positive rates</td><td>AUC=∫01ROC Curve</td><td>Offers a comprehensive view of model performance, especially for binary classification tasks.</td></tr></table>


TP (True Positive): Correctly predicted positive instances. 



TN (True Negative): Correctly predicted negative instances. 



FP (False Positive): Incorrectly predicted positive instances. 



FN (False Negative): Incorrectly predicted negative instances. 



C: Total number of classes. 


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/647dc32b-98c5-4baa-9ece-145a01181d62/cc321510aaff7acc84b8229b6186354d40507744033a60eb087aa3b7c3cf8aa3.jpg)



Fig. 2. Study area map showing monitoring well locations.


to the coast, possibly due to coastal geology. 

Hydraulic Head is strongly correlated with saturated thickness (0.57), indicating that thicker aquifers support higher groundwater levels. It also shows weak positive correlations with distance from the sea (0.29) and (Sy, 0.28). However, it has a minimal correlation with (K, 0.07), suggesting that groundwater levels are not significantly influenced by conductivity. 

Sy and K have a strong positive correlation (0.60), indicating that aquifers with higher conductivity also have better water storage potential. Saturated Thickness shows a weak negative correlation with hydraulic conductivity (-0.10), suggesting that thicker aquifer zones do not always correspond to high conductivity materials, likely due to lithological variations. 

The lack of correlation with precipitation can be attributed to the hyper-arid environment, where many days have zero precipi tation $\mathrm { { ( 0 ~ m m ) } }$ . From a numerical perspective, the predominance of such dry periods results in precipitation values being minimal or absent in much of the dataset leading to weak or no correlation with other factors such as hydraulic head or saturated thickness. This 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/647dc32b-98c5-4baa-9ece-145a01181d62/49df4ae1d57822e431d9c3375321494c88e3afdca4ffcc241932d94826bc5cca.jpg)



Fig. 3. Boxplot distributions of key hydrogeological parameters across the study area.


lack of variability in precipitation data contributes to its limited effect in the correlation analysis (Baig et al., 2024). In summary, saturated thickness, K, and Sy are key factors driving aquifer behavior, with inland areas offering better groundwater storage and transmissivity (Sowe et al., 2019). 

# 3.2. Prediction models performance

# 3.2.1. Performance

The performance of the ML models for prediction was evaluated based on key metrics including MSE, MAE, and $\mathbb { R } ^ { 2 }$ , alongside their respective train and test scores (Fig. 5). The results reveal significant variations in model efficiency and generalization. For instance, CatBoost emerged as the top-performing model with a relatively low MSE $( 5 . 8 0 \mathrm { E } \mathrm { + } 0 6 \mathrm { m } \mathrm { g } ^ { 2 } / \mathrm { L } ^ { 2 } )$ ) and the lowest MAE $( 6 5 2 . 6 5 \mathrm { m g / L } )$ on the test set, while maintaining a high $\mathbb { R } ^ { 2 }$ (0.9565), indicating excellent predictive accuracy and generalization. Although the reported 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/647dc32b-98c5-4baa-9ece-145a01181d62/ab464c65effbc1456bc02d158373a681d189aa6e389cc1958a0754e67f8a291e.jpg)



Fig. 4. Correlation heatmap of the hydro-geological parameters.


MSE values may appear large, they reflect the wide range of TDS values in the dataset (500–50,000 mg/L); the accompanying MAE and $\mathrm { R } ^ { 2 }$ confirm the models’ strong predictive performance. 

Similarly, LightGBM showed robust performance, with a slightly lower MSE $( 5 . 6 8 \mathrm { E } + 0 6 ~ \mathrm { m g } ^ { 2 } / \mathrm { L } ^ { 2 } )$ ) and high $\mathbb { R } ^ { 2 }$ (0.9574), making it another strong contender. XGBoost also demonstrated competitive accuracy $( \mathrm { R } ^ { 2 } = 0 . 9 5 1 7 )$ ), though with a slightly higher MAE $( 6 6 2 . 0 4 \mathrm { m g / L } )$ and MSE $( 6 . 4 4 \mathrm { E } \mathrm { + } 0 6 \mathrm { m } \mathrm { g } ^ { 2 } / \mathrm { L } ^ { 2 } )$ ). Other ensemble models, including Random Forest $( 6 . 6 2 \mathrm { E } \mathrm { + } 0 6 \mathrm { m } \mathrm { g } ^ { 2 } / \mathrm { L } ^ { 2 } )$ and Gradient Boosting $( 6 . 6 2 \mathrm { E } + 0 6 \mathrm { m } \mathrm { g } ^ { 2 } / \mathrm { L } ^ { 2 } )$ ), achieved consistent results with $\mathrm { R } ^ { 2 }$ values above 0.95, showcasing their effectiveness in modeling complex relationships within the data. 

Decision Tree performed surprisingly well with a strong training $\mathbb { R } ^ { 2 }$ (0.9703) but showed signs of overfitting, as seen in the test $\mathbb { R } ^ { 2 }$ (0.9447) and increasing error values $( \mathrm { M S E } = 7 . 3 7 \mathrm { E } + 0 6 ~ \mathrm { m g ^ { 2 } / L ^ { 2 } } )$ ). The LSTM model achieved an $\mathrm { R } ^ { 2 }$ of 0.9337, but its higher MSE $( 8 . 8 3 \mathrm { E } \mathrm { + } 0 6 \mathrm { m g } ^ { 2 } / \mathrm { L } ^ { 2 } )$ ) and MAE $( 9 7 0 . 4 \ \mathrm { m g / L } )$ ) suggest the need for more data. As expected, Linear Regression underperformed 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/647dc32b-98c5-4baa-9ece-145a01181d62/7faf55f3801885c231833bf589630614279388b5459fcbda613c013208f8fe41.jpg)



B)MAE


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/647dc32b-98c5-4baa-9ece-145a01181d62/1c24690e41c096cf26ef4aa97e07b862b25bd3f2d88ff5abfb1f9e5a5f1e801d.jpg)



C)R²


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/647dc32b-98c5-4baa-9ece-145a01181d62/4091d6569c2a108e39ca294c0bfc5ea379d1e9279b4f12005e538b7c6d8aa250.jpg)



Fig. 5. Performance Metrics of Prediction Models on training and testing dataset.


significantly, with a high MSE $( 5 . 6 7 \mathrm { E } + 0 7 \mathrm { m g } ^ { 2 } / \mathrm { L } ^ { 2 } )$ ) and low $\mathrm { R } ^ { 2 }$ (0.5747), indicating limited predictive power. The Support Vector Regressor (SVR) displayed the poorest performance, with a negative $\mathrm { R } ^ { 2 }$ (-0.1733) and extremely high MSE $\mathrm { 1 . 5 6 E + 0 8 \ m g ^ { 2 } / L ^ { 2 } } )$ , signifying that its predictions were worse than simply using the mean TDS value. This occurred despite extensive hyperparameter optimization (kernels, regularization), likely due to SVR’s inability to capture the non-linearities present in this hydrogeological dataset. 

The train scores were generally higher than test scores across all models, which is expected due to exposure to the training data. However, the minimal train-test discrepancies observed in most ensemble models demonstrate strong generalization. Conversely, the large gaps and errors in SVR and LSTM highlight their limitations with this dataset. Overall, CatBoost, LightGBM, and XGBoost proved to be the most effective models for this prediction task, providing a balance of accuracy, robustness, and generalizability. 

The comparison between actual and predicted TDS values during both the training and testing phases is presented in Fig. 6 and Fig. 7, offering a visual and quantitative assessment of model accuracy, generalization, and behavior across different TDS concentration ranges. The close clustering of points around the 1:1 reference line confirms strong predictive capability for all models, as supported by the high test-phase $\mathrm { R } ^ { 2 }$ values ranging from 0.9447 to 0.9574 furing the testing phase (Fig. 5). 

In the training phase (Fig. 6), nearly all models achieve near-perfect fits with minimal scatter, particularly CatBoost, XGBoost, and Random Forest, suggesting their high learning capacity. The Decision Tree shows similar behavior but slightly overfits, with a notable drop in testing performance. During the testing phase (Fig. 7), differences between models become more evident, particularly when analyzing performance across low $\left( < 1 5 , 0 0 0 \ \mathrm { m g / L } \right)$ ), medium (15,000–35,000 mg/L), and high $\mathrm { ( > 3 5 , 0 0 0 ~ m g / L ) }$ ) TDS ranges: 

• In the low-to-medium TDS range, all ensemble models perform exceptionally well, with tight scatter distribution and high $\mathbb { R } ^ { 2 }$ values. CatBoost and LightGBM show the most consistent and dense alignment around the 1:1 line, demonstrating strong accuracy and minimal deviation in this critical range for drinking and agricultural water standards. 

• In the high TDS range, prediction challenges become more visible. XGBoost and Random Forest maintain reasonable accuracy but begin to show slight underprediction for extremely high TDS values $\mathrm { ( > 4 5 , 0 0 0 ~ m g / L ) }$ ), reflected by a widening spread and some outliers. Gradient Boosting also shows this effect, though less pronounced. 

• Decision Tree, while visually aligned in the central TDS range, exhibits more noticeable variance at both extremes, particularly underpredicting high values and overpredicting some lower concentrations, consistent with its slightly lower $\mathbb { R } ^ { 2 }$ and higher MAE. 

Despite these range-specific differences, the overall test-phase $\mathbb { R } ^ { 2 }$ values remain very close among the top models: LightGBM (0.9574), CatBoost (0.9565), XGBoost (0.9517), Random Forest (0.9503), and Gradient Boosting (0.9503). This narrow spread in performance demonstrates that all models effectively capture the underlying relationships across the full TDS range, with CatBoost and LightGBM slightly outperforming others in terms of accuracy consistency across ranges and minimal outlier behavior. 

# 3.2.2. Feature importance

The normalized feature importance scores for the best-performing ML prediction models in predicting TDS are presented in Fig. 8. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/647dc32b-98c5-4baa-9ece-145a01181d62/7dc6b3c8672c86f3e0c82a271696b4e6a2bc26cddc66eccd61a6750d45b85209.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/647dc32b-98c5-4baa-9ece-145a01181d62/96a4ceb9bb8da9614a920d41ce65b8305e564394e6a4f8fa8369b9aa6bb46755.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/647dc32b-98c5-4baa-9ece-145a01181d62/daae32740bc82971eaccd2ba114bf9d3a684cc134e2eac4f88c01fef29ae830f.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/647dc32b-98c5-4baa-9ece-145a01181d62/56f34f4c935075043c1615938fb3f28310f89d89fba450f97c312d30c630084a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/647dc32b-98c5-4baa-9ece-145a01181d62/911f2f2efd317fcb0c31e9ca61a529066b4da17beedd16631666e70b2fa80c25.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/647dc32b-98c5-4baa-9ece-145a01181d62/28386bb0a91ef944de4205fc7fdadd04e8e54aef72c240e40159f60e0201d673.jpg)



Fig. 6. Scatter plots of predicted vs. actual TDS values for best-performing ML models during the training phase.


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/647dc32b-98c5-4baa-9ece-145a01181d62/2d3dec7997489360011c85e1dd02fe8aceb1873e27137e7dd27504bc2268a4eb.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/647dc32b-98c5-4baa-9ece-145a01181d62/c8eccaa08d57c80ec455cac51e9e5b0a4b6ebfbb871fec979255089d17d8d05b.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/647dc32b-98c5-4baa-9ece-145a01181d62/3a205771e9814aa599179096e1ad68381a18d3310eeec6c8f3fd4f6f51a46ffc.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/647dc32b-98c5-4baa-9ece-145a01181d62/1eceed0ed491a84effc2d21bb7c7c66c5dfb7d02973c3d7f9aa3023f21a5796c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/647dc32b-98c5-4baa-9ece-145a01181d62/99afac41b3f946effd5301c3ac58b8fe06360587ff98124096af759fec5693c1.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/647dc32b-98c5-4baa-9ece-145a01181d62/f6182510a8761525427cf559bbe778624cedd553c3d8fc6583d4aaaa07ce4e57.jpg)



Fig. 7. Scatter plots of predicted vs. actual TDS values for the best-performing ML models during the testing phase.


These scores indicate the relative significance of each feature in the model decision-making process. For most models, Hydraulic Head emerged as the most influential feature, with the highest normalized importance scores matching previous studies (Chachadi and Ferreira, 2001; Parizi et al., 2019). Gradient Boosting and Random Forest assigned it the largest weight, with importance scores of 0.58 and 0.56, respectively, indicating that this variable plays a critical role in the prediction of TDS. Similarly, Decision Tree also emphasized Hydraulic Head, assigning it a high score of 0.6175. 

Distance from Sea ranked as the second most important feature for many models, particularly XGBoost and CatBoost, which assigned scores of 0.705 and 0.3465, respectively. LightGBM also highlighted its significance, giving it a notable score of 0.129. This significance aligns with existing literature; for example, in the GALDIT method, hydraulic head and distance to the sea are assigned the highest weights. This suggests that proximity to the sea significantly influences TDS predictions, likely due to its impact on salinity. 

The importance of Saturated Thickness varied across models. LightGBM assigned it a relatively high importance (0.246), but its relevance was comparatively low for other models, such as XGBoost (0.02) and Decision Tree (0.023). This variability indicates that its impact on TDS prediction may depend on the specific algorithm used. Precipitation had a lower impact across the models, with many, including XGBoost and Random Forest, assigning it an importance score of 0. This suggests that precipitation is not a primary driver in these models. However, LightGBM assigned it some weight (0.108), highlighting its localized relevance in certain cases. K and Sy were generally of minor importance, with relatively low normalized scores across the board. CatBoost and Gradient Boosting assigned modest weights to these features (e.g., 0.143 for K in CatBoost and 0.08 for Sy in Gradient Boosting), indicating that while they may contribute to model performance, their impact is limited compared to Hydraulic Head or Distance from Sea. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/647dc32b-98c5-4baa-9ece-145a01181d62/60e6d949b01fd5ef4169be2a052802cfae63ff319d95478efd903c0566c7ea3e.jpg)



Fig. 8. Normalized feature importance/weights across the top-performing models.


K, Sy, and saturated thickness are well-established as critical factors influencing SWI due to their role in governing groundwater flow and storage (Singh, 2014). However, their minimal feature importance in the current data-driven models could be attributed to several factors. For instance, limited variability in their values across the dataset might reduce their predictive power, while features such as hydraulic head and distance to the sea may show stronger correlations with the target variable (TDS), overshadowing their influence. Additionally, machine learning models often prioritize features with more direct correlations or significant non-linear patterns, potentially downplaying the indirect or complex effects of hydraulic conductivity and Sy. In addition, despite its important the interdependence of saturated thickness and hydraulic head may also dilute its individual contribution. 

# 3.2.3. Prediction models empirical formulas

The ML model runs and feature importance analysis for the top-performing prediction models, XGBoost, Random Forest, and Gradient Boosting, were employed in an alternative approach to develop a linear relationship between the parameters, their weights, and the TDS index estimation. To establish this relationship, the coefficient of each parameter was represented by its normalized feature importance (Table 4). The linear combination of parameter weights and their respective values (weighted sum) was then used to compute an index for each data point, serving as the basis for estimating TDS. 

The TDS levels—freshwater (F), brackish water (B), and saltwater (S)—were defined using the same threshold ranges adopted throughout the study. For each data point, weighted sums of the input parameters were computed to generate an index value. These index values were then grouped into ranges corresponding to their respective TDS levels (F, B, or S). While this empirical approach was also applied to other well-performing ML models such as LightGBM and CatBoost, overlapping index values among TDS ranges in these models reduced the reliability of this method for salinity estimation. Furthermore, it is important to note that this approach is fundamentally different from the subsequent classification models, as it relies solely on a linear relationship derived from the pre diction models to provide a rough estimate of TDS. 

The linear formulas associated with each model, along with their corresponding index (I) ranges, are presented in Table 5. It is important to perform the index estimation sequentially, starting from the highest TDS values, to address the issue of brackish water zones overlapping with other categories. Brackish water posed the greatest challenge due to its overlapping characteristics with both freshwater and saltwater. This was mitigated by subdividing the brackish water zone into narrower index ranges, ensuring a more accurate classification. 

It should be noted that the use of parameters with different units in the empirical formula is justified by the data-driven nature of the approach, which utilizes ML to identify relationships between hydrogeological parameters and TDS levels. The ML model assigns weights to these parameters based on their importance, creating a dimensionless index that encapsulates their combined influence. This index provides a practical tool for estimating TDS as elaborated in Table 5. While the relationship is statistical rather than physical, it is derived from real-world data and effectively captures system patterns, offering a rapid and efficient method for assessing TDS levels in water resource management. 

The resultant TDS estimation framework is tailored to the study area, with exclusive index ranges for each ML model. The weighted sum of parameter indices can reliably determine the TDS category, provided the index falls within the stipulated ranges. If the calculated index falls outside these ranges, it should be considered “Uncertain.” For example, the normalized parameter weights in the models were predominantly attributed to distance from the sea and hydraulic head. While aquifer hydraulic properties (K and Sy) contributed to the models, their weights were minimal. Additionally, the models neglected the impact of precipitation, likely due to the prevalence of zero values in daily precipitation data in this hyper-arid environment. 

These empirical formulas offer a systematic and efficient approach to estimate TDS. Moreover, the proposed method, within an acceptable margin of uncertainty, provides a practical means to estimate TDS levels within an aquifer using linear equations. It is important to note that the TDS results reflect the expected concentrations at the surface during groundwater extraction and do not account for stratification within the aquifer. In addition, the derived empirical formulas are site-specific and applicable to the current study area unless validated elsewhere. The primary objective is to establish such formulas as pragmatic decision-making tools tailored to the local hydrogeological context. 

# 3.3. Classification models performance

# 3.3.1. Performance

A comprehensive comparison of various classification models based on their performance metrics, including Accuracy, Precision, Recall, F1-score (Micro and Macro), and AUC, in classifying TDS categories are presented in Fig. 7. These metrics collectively evaluate how effectively the models classify TDS into the appropriate categories. Among the models, XGBoost, CatBoost, and Gradient Boosting emerged as the top performers, achieving Accuracy values exceeding $9 7 . 6 \%$ and AUC scores nearing 0.9986. These results indicate their exceptional capability in handling the dataset and making accurate predictions. Random Forest also demonstrated strong 


Table 4 Parameter coefficients for corresponding ML models.


<table><tr><td>Model</td><td>Distance from Sea</td><td>Hydraulic Head</td><td>Saturated Thickness</td><td>K</td><td>Sy</td></tr><tr><td>XGBoost</td><td>0.705</td><td>0.180</td><td>0.020</td><td>0.000</td><td>0.095</td></tr><tr><td>Random Forest</td><td>0.320</td><td>0.560</td><td>0.025</td><td>0.045</td><td>0.050</td></tr><tr><td>Gradient Boosting</td><td>0.230</td><td>0.580</td><td>0.030</td><td>0.080</td><td>0.080</td></tr></table>


Table 5 Linear formulas for TDS estimation and corresponding index ranges.


<table><tr><td>Model</td><td>Formula</td><td>TDS Index Range</td></tr><tr><td>XGBoost</td><td>0.705D + 0.8H + 0.02ST + 0.095Sy</td><td>S→2.5 &lt; I &lt; 4.80F→7.2 &lt; I &lt; 14.1B→0.47 &lt; I &lt; 14.7</td></tr><tr><td>Random Forest</td><td>0.32D + 0.56H + 0.025ST + 0.045K + 0.05Sy</td><td>F→13.5 ≤ I ≤ 29.6S→4.08 ≤ I ≤ 8.09B→-4.3 ≤ I ≤ 29.7</td></tr><tr><td>Gradient Boosting</td><td>0.23D + 0.58H + 0.03ST + 0.08K + 0.08Sy</td><td>F→16 ≤ I ≤ 34S→5 ≤ I ≤ 11B→-3.78 &lt; I ≤ 33.29</td></tr></table>


D: distance to sea; H: Hydraulic head; ST: Saturated Thickness; K: Hydraulic conductivity: Sy: Specific yield; I: weight and parameters sum product Index; F: Freshwater; B: Brackish water; S: Saltwater 


performance, with an Accuracy of $9 7 . 6 \%$ and an AUC of 0.9973, only slightly trailing the leading models. 

Moderate performance was observed in models like KNN, LightGBM, and Decision Tree, which achieved Accuracy values ranging between $9 6 . 7 ~ \%$ and $9 7 . 2 \%$ . Despite slightly lower Accuracy compared to the top models, these algorithms maintained high AUC scores above 0.994, indicating their robustness in separating TDS categories effectively. Neural network models, including Simple and Deep Neural Networks, performed well, although the Simple Neural Network outperformed its deeper counterpart with an Accuracy of $9 6 . 5 7 \%$ compared to $9 5 . 9 2 \%$ . Both, however, exhibited strong classification capabilities, with AUC values of 0.9973 and 0.9966, respectively. 

In contrast, Naive Bayes and AdaBoost displayed lower performance. Naive Bayes achieved an Accuracy of $8 7 . 6 7 \ \%$ and an AUC of 0.9562, while AdaBoost lagged significantly behind with an Accuracy of $7 6 . 0 1 \ \%$ and an AUC of 0.9381. These results suggest that these models may struggle with the complexity of the TDS dataset. Across all models, the AUC values remained consistently high for most, indicating strong class separability. Additionally, the Micro and Macro averages of Precision and Recall were balanced for the top-performing models, further underscoring their reliability in classifying TDS categories. 

In conclusion, ensemble methods such as XGBoost, CatBoost, Gradient Boosting, and Random Forest demonstrated superior performance, making them the most suitable models for this classification task. While simpler models like Logistic Regression and KNN performed adequately, they did not surpass the ensemble methods in effectiveness. On the other hand, AdaBoost and Naive Bayes exhibited limitations in their predictive capabilities, making them less suitable for classifying TDS categories in this dataset. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/647dc32b-98c5-4baa-9ece-145a01181d62/fafefab362396882877f8d681b523039a557fe578f99a9c865b090ae9a9e3eb7.jpg)



Fig. 9. Classification model performance metrics.



Table 6 Classification ML models confusion matrices summary.


<table><tr><td>Model</td><td>Brackish→Brackish Accuracy (BB)</td><td>Brackish→Freshwater Misclass. (BF)</td><td>Freshwater→Freshwater Accuracy (FF)</td><td>Saltwater→Saltwater Accuracy (SS)</td><td>Misclassification Patterns</td></tr><tr><td>Adaboost</td><td>Moderate</td><td>High</td><td>Low</td><td>High</td><td rowspan="2">Struggles with BF (333) and FB (276).Excellent across all categories with minimal misclassification.</td></tr><tr><td>Catboost</td><td>High</td><td>Very Low</td><td>High</td><td>High</td></tr><tr><td>Decision Tree</td><td>High</td><td>Low</td><td>High</td><td>High</td><td>Similar to Catboost with slightly more misclassifications.</td></tr><tr><td>DNN</td><td>High</td><td>Very Low</td><td>High</td><td>High</td><td>Strong in SS, struggles minimally with FB (7).</td></tr><tr><td>Gradient Boosting</td><td>High</td><td>Very Low</td><td>High</td><td>High</td><td>Consistently accurate across all categories.</td></tr><tr><td>KNN</td><td>High</td><td>Moderate</td><td>High</td><td>Moderate</td><td>Struggles with BS (31) and FS (1).</td></tr><tr><td>LightGBM</td><td>High</td><td>Very Low</td><td>High</td><td>High</td><td>Performs well, slightly worse than Gradient Boosting.</td></tr><tr><td>Logistic Regression</td><td>Moderate</td><td>Moderate</td><td>Low</td><td>High</td><td>Misclassifications in BF (39) and FB (41).</td></tr><tr><td>Naive Bayes</td><td>Low</td><td>Very Low</td><td>High</td><td>High</td><td>Misclassifications in FB (254) and FS (1).</td></tr><tr><td>Random Forest</td><td>High</td><td>Very Low</td><td>High</td><td>High</td><td>Performs similarly to Catboost and Gradient Boosting.</td></tr><tr><td>Simple Neural Network</td><td>Moderate</td><td>Very Low</td><td>High</td><td>High</td><td>Identical to SVM.</td></tr><tr><td>SVM</td><td>Moderate</td><td>Very Low</td><td>High</td><td>High</td><td>Consistent with Simple Neural Network performance.</td></tr><tr><td>XGBoost</td><td>High</td><td>Very Low</td><td>High</td><td>High</td><td>Balanced performance with minor errors.</td></tr></table>


BB $=$ Brackish-to-Brackish correct classifications 



BF $=$ Brackish-to-Freshwater misclassifications 



$\mathbf { B } \mathbf { S } =$ Brackish-to-Saltwater misclassifications 



FB = Freshwater-to-Brackish misclassifications 



$\mathrm { F F = }$ Freshwater-to-Freshwater correct classifications 



$\mathbf { F S } =$ Freshwater-to-Saltwater misclassifications 



$\mathbf { S B } =$ Saltwater-to-Brackish misclassifications 



$\mathbf { S } \mathbf { F } =$ Saltwater-to-Freshwater misclassifications 



${ \bf S } { \bf S } = { }$ Saltwater-to-Saltwater correct classifications 


# 3.3.2. Confusion matrices

The analysis of the confusion matrices reveals clear trends in the performance of the various models across the three water cat egories: Brackish (B), Freshwater (F), and Saltwater (S) as summarized in Table 6. Overall, models such as Catboost, Gradient Boosting, Random Forest, XGBoost, and LightGBM demonstrate consistently high accuracy in predicting Brackish water (BB) and Freshwater (FF) categories, with minimal misclassifications. These models show their strength in handling the complexities of classification tasks, achieving particularly strong results in correctly identifying Saltwater (SS) samples, as evidenced by their high SS values across all confusion matrices. 

Adaboost demonstrates the poorest performance in distinguishing between water types, particularly struggling with Brackish water predictions. The model misclassified 333 Brackish water samples as Freshwater (BF) and 276 Freshwater samples as Brackish (FB), representing substantial confusion between these adjacent salinity categories. These 609 combined misclassifications between Brackish and Freshwater categories highlight the fundamental limitation of Adaboost in capturing the subtle hydrogeochemical boundaries that separate these water types, making it the least suitable model for this classification task. Naive Bayes also faces challenges, notably in predicting FB and FS categories, likely due to its inherent limitations, such as the assumption of feature in dependence, which might not hold true in this context. 

For Saltwater predictions (SS), most models, including DNN, Gradient Boosting, and XGBoost, excel, showcasing a high level of accuracy. However, KNN slightly underperforms here, with noticeable misclassifications into Brackish (SB) and Freshwater (FS) categories. Similarly, Logistic Regression shows moderate performance with higher misclassification rates, especially in BF and FB categories. 

Interestingly, both the Simple Neural Network and SVM exhibit identical performance, highlighting their consistency in accurately predicting all three categories. These models perform well overall, but their ability to handle complex misclassification cases is slightly overshadowed by top-performing models like Catboost and Random Forest. 

The summary of performance, effectively captures the strengths and limitations of each model, providing a comprehensive overview for evaluating their suitability in the study. Catboost, Gradient Boosting, and Random Forest emerge as the most reliable models with consistently high accuracy across all categories and minimal misclassifications. Adaboost and Naive Bayes lag behind, with significant errors in key areas like BF and FB, indicating a need for careful consideration when selecting these methods for similar classification tasks. 

# 4. Conclusion

This study highlights the pivotal role of advanced ML models in addressing the challenges of TDS prediction and classification as indication of SWI. Ensemble methods such as XGBoost, CatBoost, Gradient Boosting, and Random Forest consistently outperformed other approaches, making them particularly effective for both prediction and classification tasks. Key hydrogeological parameters, including hydraulic head and distance from the sea, were identified as dominant predictors, aligning with established groundwater dynamics principles. Additionally, the findings enabled the derivation of a framework of linear relationships for TDS estimation, representing a state-of-the-art approach. 

The findings underscore the reliability of ML models in managing complex hydrogeological datasets, offering valuable insights for water resource management. This work demonstrates the potential of data-driven approaches to deepen understanding and improve the management of groundwater systems, particularly in regions prone to salinity intrusion. These results pave the way for enhanced predictive frameworks and more sustainable groundwater management strategies. 

While the current study offers a robust framework for predicting salinity levels using high-resolution data and advanced ML models, several limitations should be acknowledged. One key limitation is the exclusion of vertical salinity or TDS stratification within the aquifer. Stratification can significantly influence the accuracy of salinity intrusion assessments, particularly in heterogeneous systems. Capturing such vertical variability would require comprehensive water quality monitoring at multiple depths, involving more advanced field sampling and logging techniques. 

Additionally, while the study relied on a rich dataset spanning around 4 years with daily temporal resolution, the approach focused primarily on static features for predictive modeling. Future work could expand on this by incorporating time-dependent or event-based dynamics to improve the temporal sensitivity of the predictions, especially under transient hydrological conditions. The adoption of adaptive AI techniques could also help address missing data, improve data consistency, and correct anomalies from in-situ sensors, ultimately enhancing the reliability of the modeling output. 

Another noteworthy consideration is the limited influence of precipitation on salinity predictions in this study, which can be attributed to the hyper-arid climatic conditions and the high frequency of zero precipitation values in the dataset. While precipitation showed minimal weight in the current model, its role may be significantly more influential in other climatic regions, particularly those with higher and more variable rainfall patterns. Thus, the developed framework is potentially adaptable to different hydrogeological and climatic settings, including karstic aquifers, where recharge dynamics and flow patterns differ markedly from porous media systems. In such contexts, incorporating high-resolution precipitation data, ideally at an hourly scale, could allow for the detection of event-driven responses, such as flash recharge events, that may substantially influence SWI patterns. 

Lastly, the modeling approach developed in this study could serve as a basis for region-specific customization. Future research may consider integrating stratified sampling strategies, event-based analysis, and site-specific aquifer characteristics to generalize the applicability of the method across diverse coastal aquifers globally. In addition, incorporating real-time monitoring data and adaptive learning techniques could further enhance the model responsiveness to dynamic hydrogeological conditions. 

# CRediT authorship contribution statement

Mohsen Sherif: Writing – review & editing, Validation, Supervision, Conceptualization. Faisal Baig: Software. Luqman Ali: Software. Abdel Azim Ebraheem: Writing – review & editing, Data curation. Ahmed Sefelnasr: Writing – review & editing, Validation, Methodology, Investigation, Data curation. Assaad Kassem: Writing – original draft, Validation, Investigation, Formal analysis, Conceptualization. 

# Declaration of Competing Interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper. 

# Acknowledgement

This research was supported by the National Water and Energy Center, United Arab Emirates University. 

# Appendix A. Supporting information

Supplementary data associated with this article can be found in the online version at doi:10.1016/j.ejrh.2025.102664. 

# Data availability

Data will be made available on request. 

# References



Badaruddin, S., Werner, A.D., Morgan, L.K., 2015. Water table salinization due to seawater intrusion. Water Resour. Res. 51 (10), 8397–8408. https://doi.org/ 10.1002/2015WR017098. 





Baig, F., Ali, L., Faiz, M.A., Chen, H., Sherif, M., 2024. How accurate are the machine learning models in improving monthly rainfall prediction in hyper arid environment? J. Hydrol. 633, 131040. https://doi.org/10.1016/j.jhydrol.2024.131040. 





Barlow, P.M., 2003. Ground Water Freshw. Saltwater Environ. Atl. Coast. 





BinMakhashen, G.M., Benaafi, M., 2024. Predicting seawater intrusion in coastal areas using machine learning: a case study of arid coastal aquifers, Saudi Arabia. Groundw. Sustain. Dev. 26, 101300. https://doi.org/10.1016/J.GSD.2024.101300. 





Bordbar, M., Neshat, A., Javadi, S., Pradhan, B., Dixon, B., Paryani, S., 2022. Improving the coastal aquifers’ vulnerability assessment using SCMAI ensemble of three machine learning approaches. Nat. Hazards 110 (3), 1799–1820. https://doi.org/10.1007/S11069-021-05013-Z/METRICS. 





Cao, T., Han, D., Song, X., 2021. Past, present, and future of global seawater intrusion research: a bibliometric analysis. J. Hydrol. 603, 126844. https://doi.org/ 10.1016/J.JHYDROL.2021.126844. 





Chachadi, A.G., Ferreira, J.P.L., 2001. Sea water intrusion vulnerability mapping of aquifers using the GALDIT method. coastin—a coast. Policy Res. Newsl. 





Dieter, C.A., Maupin, M.A., Caldwell, R.R., Harris, M.A., Ivahnenko, T.I., Lovelace, J.K., Barber, N.L., & Linsey, K.S. (2018). Estimated use of water in the United States in 2015. https://doi.org/10.3133/cir1441. 





Eissa, M.A., Mahmoud, H.H., Shouakar-Stash, O., El-Shiekh, A., Parker, B., 2016. Geophysical and geochemical studies to delineate seawater intrusion in bagoush area, northwestern coast, Egypt. J. Afr. Earth Sci. 121, 365–381. https://doi.org/10.1016/J.JAFREARSCI.2016.05.031. 





El Bilali, A., Taleb, A., Nafii, A., Alabjah, B., Mazigh, N., 2021. Prediction of sodium adsorption ratio and chloride concentration in a coastal aquifer under seawater intrusion using machine learning models. Environ. Technol. Innov. 23, 101641. https://doi.org/10.1016/J.ETI.2021.101641. 





Grima-Olmedo, J., Ballesteros-Navarro, B., Pulido-Velazquez, D., Renau-Prunonosa, ˜ A., Alcal´a, F.J., Llopis-Albert, C., Jim´enez-Gavil´an, P., Milkov-Ivanov, N., Baena-Ruiz, L., Grima-Olmedo, C., 2023. A framework to assess natural chloride background in coastal aquifers affected by seawater intrusion in eastern Spain. Vol. 15, 2728 Water 2023 15 (15), 2728. https://doi.org/10.3390/W15152728. 





Hamed, Y., Hadji, R., Redhaounia, B., Zighmi, K., Baali, ˆ F., El Gayar, A., 2018. Climate impact on surface and groundwater in north Africa: a global synthesis of findings and recommendations. euro-mediterranean journal for environmental. Integration 3 (1), 1–15. https://doi.org/10.1007/S41207-018-0067-8/FIGURES/10. 





Hodson, T.O., 2022. Root-mean-square error (RMSE) or mean absolute error (MAE): when to use them or not. Geosci. Model Dev. 15 (14), 5481–5487. https://doi. org/10.5194/gmd-15-5481-2022. 





Huang, F., Huang, J., Jiang, S.H., Zhou, C., 2017. Prediction of groundwater levels using evidence of chaos and support vector machine. J. Hydroinformatics 19 (4), 586–606. https://doi.org/10.2166/HYDRO.2017.102. 





Jasechko, S., Perrone, D., Seybold, H., Fan, Y., Kirchner, J.W., 2020. Groundwater level observations in 250,000 coastal US wells reveal scope of potential seawater intrusion, 1 Nat. Commun. 2020 11 11 (1), 1–9. https://doi.org/10.1038/s41467-020-17038-2. 





Kassem, A., Sefelnasr, A., Ebraheem, A.A., Sherif, M., 2024b. Seawater intrusion physical models: a bibliometric analysis and review of mitigation strategies. J. Hydrol. 634, 131135. https://doi.org/10.1016/j.jhydrol.2024.131135. 





Kassem, A., Ali, K.E.C., Sefelnasr, A., et al., 2025. A Hybrid Modeling Framework for Designing Subsurface Barriers to Mitigate Seawater Intrusion in Coastal Aquifers. Earth Syst Environ. https://doi.org/10.1007/s41748-025-00727-7. 





Kassem, A., El Cheikh Ali, K., Sefelnasr, A., Sherif, M., 2024a. Optimization of pumping and injection regimes for mitigation of seawater intrusion. Resour. Environ. Sustain., 100140 https://doi.org/10.1016/j.resenv.2023.100140. 





Kushwaha, N.L., Rajput, J., Suna, T., Sena, D.R., Singh, D.K., Mishra, A.K., Sharma, P.K., Mani, I., 2023. Metaheuristic approaches for prediction of water quality indices with relief algorithm-based feature selection. Ecol. Inform. 75, 102122. https://doi.org/10.1016/J.ECOINF.2023.102122. 





Loyola-Gonzalez, O., 2019. Black-Box vs. White-box: understanding their advantages and weaknesses from a practical point of view. IEEE Access 7, 154096–154113. https://doi.org/10.1109/ACCESS.2019.2949286. 





Neumann, B., Vafeidis, A.T., Zimmermann, J., Nicholls, R.J., 2015. Future coastal population growth and exposure to Sea-Level rise and coastal flooding - a global assessment. PLOS ONE 10 (3), e0118571. https://doi.org/10.1371/JOURNAL.PONE.0118571. 





Ozer, D.J., 1985. Correlation and the coefficient of determination. Psychol. Bull. 97 (2), 307–315. https://doi.org/10.1037/0033-2909.97.2.307. 





Panthi, J., Pradhanang, S.M., Nolte, A., Boving, T.B., 2022. Saltwater intrusion into coastal aquifers in the contiguous United States — a systematic review of investigation approaches and monitoring networks. Sci. Total Environ. 836, 155641. https://doi.org/10.1016/J.SCITOTENV.2022.155641. 





Parizi, E., Hosseini, S.M., Ataie-Ashtiani, B., Simmons, C.T., 2019. Vulnerability mapping of coastal aquifers to seawater intrusion: review, development and application. J. Hydrol. 570, 555–573. https://doi.org/10.1016/j.jhydrol.2018.12.021. 





Prusty, P., Farooq, S.H., 2020. Seawater intrusion in the coastal aquifers of India - a review. HydroResearch 3, 61–74. https://doi.org/10.1016/J. HYDRES.2020.06.001. 





Roy, D.K., Datta, B., 2020. Saltwater intrusion prediction in coastal aquifers utilizing a weighted-average heterogeneous ensemble of prediction models based on Dempster-Shafer theory of evidence. Hydrol. Sci. J. 65 (9), 1555–1567. https://doi.org/10.1080/02626667.2020.1749764. 





Roy, D.K., Paul, C.R., Munmun, T.H., Datta, B., 2024. An automatic model selection-based machine learning approach to predict seawater intrusion into coastal aquifers. Environ. Earth Sci. 83 (9), 287. https://doi.org/10.1007/s12665-024-11589-z. 





Schluchter, M.D., 2005. Mean square error. In Encyclopedia of Biostatistics. Wiley. https://doi.org/10.1002/0470011815.b2a15087. 





Sefelnasr, A., Sherif, M., 2014. Impacts of seawater rise on seawater intrusion in the Nile delta aquifer, Egypt. Groundwater 52 (2), 264–276. https://doi.org/10.1111/ gwat.12058. 





Sherif, M., Singh, V.P., 1999. Effect of climate change on sea water intrusion in coastal aquifers. Hydrol. Process. 13 (8), 1277–1287. https://doi.org/10.1002/(SICI) 1099-1085(19990615)13:8<1277:AID-HYP765>3.0.CO;2-W. 





Sherif, M., Kacimov, A., Javadi, A., Ebraheem, A.A., 2012. Modeling groundwater flow and seawater intrusion in the coastal aquifer of wadi ham, UAE. Water Resour. Manag. 26 (3), 751–774. https://doi.org/10.1007/s11269-011-9943-6. 





Singh, A., 2014. Optimization modelling for seawater intrusion management. J. Hydrol. 508, 43–52. https://doi.org/10.1016/j.jhydrol.2013.10.042. 





Sowe, M.A., Sadhasivam, S., Mostafa, M., Sherif, M., 2019. Modeling the mitigation of seawater intrusion by pumping of brackish water from the coastal aquifer of wadi ham, UAE. Sustain. Water Resour. Manag. 5 (4), 1435–1451. https://doi.org/10.1007/s40899-018-0271-3. 





Tas¸an, M., Tas¸an, S., Demir, Y., 2023. Estimation and uncertainty analysis of groundwater quality parameters in a coastal aquifer under seawater intrusion: a comparative study of deep learning and classic machine learning methods. Environ. Sci. Pollut. Res. 30 (2), 2866–2890. https://doi.org/10.1007/s11356-022- 22375-4. 





UNEP-WCMC, 2007. a spatial analysis approach to the global delineation of dryland areas of relevance to the cbd programme of work on dry and subhumid lands [Data set]. UN Environment Programme World Conservation Monitoring Centre. 〈https://data-gis.unep-wcmc.org/server/rest/services/Hosted/UNCCD_CBD_drylands2007/ FeatureServer〉. 





Werner, A.D., Bakker, M., Post, V.E.A., Vandenbohede, A., Lu, C., Ataie-Ashtiani, B., Simmons, C.T., Barry, D.A., 2013. Seawater intrusion processes, investigation and management: recent advances and future challenges. Adv. Water Resour. 51, 3–26. https://doi.org/10.1016/j.advwatres.2012.03.004. 





Xu, C.-Y., Xiong, L., Singh, V.P., 2017. Black-Box hydrological models. In Handbook of Hydrometeorological Ensemble Forecasting. Springer Berlin Heidelberg, pp. 1–48. https://doi.org/10.1007/978-3-642-40457-3_21-1. 

