# Water Resources Research

# RESEARCH ARTICLE

10.1029/2024WR038898 

# Key Points:

- A new deep-learning framework GeoFUSE is developed for rapid and accurate seawater intrusion simulations and data assimilation 

- U-net Fourier neural operator acts as surrogate model to reduce simulation time from hours to seconds, achieve a speedup of 360,000 times 

- Ensemble Smoother with Multiple Data Assimilation (ESMDA), is applied to reduce uncertainty in geomodels and flow predictions 

# Correspondence to:

S.Jiang, 

sujiang@andrew.cmu.edu 

# Citation:

Jiang, S., Liu, C., & Dwivedi, D. (2025). Geofuse: An efficient surrogate model for seawater intrusion prediction and uncertainty reduction. Water Resources Research, 61, e2024WR038898. https://doi.org/10.1029/2024WR038898 

Received 13 SEP 2024 

Accepted 13 JUL 2025 

# Author Contributions:

Conceptualization: Su Jiang, 

Dipankar Dwivedi 

Funding acquisition: Dipankar Dwivedi 

Methodology: Su Jiang 

Software: Su Jiang, Chuyang Liu 

Supervision: Dipankar Dwivedi 

Writing - original draft: Su Jiang 

Writing - review & editing: 

Chuyang Liu, Dipankar Dwivedi 

© 2025. The Author(s). 

This is an open access article under the terms of the Creative Commons 

Attribution License, which permits use, distribution and reproduction in any medium, provided the original work is properly cited. 

# GeoFUSE: An Efficient Surrogate Model for Seawater Intrusion Prediction and Uncertainty Reduction

Su Jiang $^{1,2}$ , Chuyang Liu $^{1}$ , and Dipankar Dwivedi $^{1}$ 

$^{1}$ Lawrence Berkeley National Laboratory, Berkeley, CA, USA, $^{2}$ Department of Civil and Environmental Engineering, Carnegie Mellon University, Pittsburgh, PA, USA 

Abstract Seawater intrusion into coastal aquifers poses a significant threat to groundwater resources, particularly with rising sea levels due to climate change. Accurate modeling and robust uncertainty quantification of seawater intrusion are crucial for effective groundwater management. However, traditional numerical methods are computationally expensive, often requiring days to weeks for ensemble-based uncertainty quantification. To address these challenges, we develop GeoFUSE, a framework that integrates the U-net Fourier neural operator for high-fidelity surrogate modeling, Principal Component Analysis for geological model dimension reduction, and the Ensemble Smoother with Multiple Data Assimilation for uncertainty quantification. GeoFUSE enables fast and efficient seawater intrusion simulations while significantly reducing uncertainty in flow predictions. We apply GeoFUSE to a 2D cross-section of the Beaver Creek tidal stream-floodplain system in Washington State, demonstrating its capabilities and adaptability to hydrogeological systems. The framework achieves a speedup of 360,000 times compared to high-fidelity numerical simulations, reducing simulation times from hours to seconds while maintaining predictive accuracy. By integrating measurement data from monitoring wells, GeoFUSE further reduces geological uncertainty and improves the predictive accuracy of salinity distribution over a 20-year period. Our results demonstrate that GeoFUSE significantly enhances computational efficiency, providing a robust tool for real-time uncertainty quantification in groundwater management. Future work will extend GeoFUSE to 3D models and incorporate additional factors such as sea-level rise and extreme weather events, broadening its applicability to a wider range of coastal and subsurface flow systems. 

Plain Language Summary Seawater intrusion is an increasing threat to coastal areas due to climate change and rising sea levels. Predicting the movement of seawater through underground aquifers is essential for managing coastal water resources. However, traditional hydrogeological modeling often faces challenges including nonlinear dynamics, inherent uncertainties, and high computational costs. We developed a deep-learning-based framework, GeoFUSE, for rapid and accurate subsurface flow simulations and uncertainty reduction by assimilating measurement data. Using a U-net Fourier neural operator surrogate model, we significantly accelerate the simulation process, while an ensemble-based data assimilation method reduces the uncertainty in salinity distribution predictions. We demonstrate the effectiveness of the framework using the Beaver Creek tidal stream-floodplain system. 

# 1. Introduction

Seawater intrusion into freshwater aquifers, driven by climate change and groundwater exploitation, has become an increasing threat to subsurface systems in coastal regions worldwide (Ketabchi et al., 2016; Werner et al., 2013). The effects of seawater intrusion can be detrimental to both the environment and human activities, including contamination of freshwater and drinking water, disruption of ecosystems, impacts on agriculture, and damage to infrastructure. Efficient and accurate modeling of seawater intrusion is crucial for predicting the movement of the saltwater front and ensuring the sustainability of groundwater resources and ecosystems. 

Various modeling techniques have been developed to predict the impact of seawater intrusion on coastal aquifers. Hydrologic simulators, such as SEAWAT (Langevin et al., 2008; Langevin & Guo, 2006), SUTRA (Provost & Voss, 2019), and PFLOTTRAN (Hammond et al., 2014; Yabusaki et al., 2020), are commonly used to simulate variable density groundwater flow and solute transport in both conceptual and real-site models. However, high-fidelity forward simulations over long periods are computationally expensive, particularly when accounting for pressure changes caused by daily tidal effects. Additionally, these simulations require detailed parameterization 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/e3206ce854f38388c1efe231c37b998272b24315edcc522e53bff18c15809ac5.jpg)


of aquifer properties, informed by both experiments and numerical modeling. The incomplete characterization of aquifer parameters in heterogeneous systems introduces significant uncertainties in flow predictions. Model calibration and data assimilation are essential for reducing these uncertainties, yet they remain computationally intensive due to the need for numerous forward runs. This work aims to reduce computational costs, enabling more efficient predictions and uncertainty reduction in geological models. 

Surrogate models have been developed to approximate high-fidelity simulations and address computational challenges in subsurface flow modeling. These include artificial neural networks for multi-objective optimization (Bhattacharjya & Datta, 2009), genetic programming and modular neural networks (Sreekanth & Datta, 2010), Evolutionary Polynomial Regression (Hussain et al., 2015), and Gaussian process emulators (Rajabi & Ketabchi, 2017). These models often focus on specific quantities within simulation-optimization schemes and may not effectively capture the temporal evolution of state variables, such as the spatial distribution of flow and salinity predictions, across entire simulation domains, particularly in geologically complex areas. 

In contrast, recent deep learning approaches have demonstrated significant potential in capturing the temporal evolution of dynamic state variables, particularly for spatiotemporal flow predictions in subsurface systems. For instance, Mo et al. (2019) developed deep autoregressive neural networks for contamination transport predictions, and Zhou and Tartakovsky (2021) used convolutional neural networks to identify contaminant sources. Other advancements include the recurrent residual U-net for two-phase flow problems (Tang et al., 2020), which has been further extended for multi-fidelity systems (Jiang & Durlofsky, 2023) and various geological scenarios (Han et al., 2024). The Fourier neural operator (FNO) (Li et al., 2020), designed to model fluid dynamics in infinite-dimensional Fourier spaces, and the U-FNO, which integrates FNO with a U-net architecture to improve accuracy and efficiency in geological carbon storage (Wen et al., 2022), are notable innovations. U-FNO has also been successfully applied to groundwater contamination problems, predicting flow responses under varying parameter inputs and boundary conditions (Meray et al., 2024). 

U-FNO has been demonstrated to capture both global and local dependencies, making it effective for modeling salinity dynamics and nonlinear interactions between saltwater and freshwater flows in seawater intrusion problems. Seawater intrusion dynamics are influenced by tidal variations, variable boundary conditions, and evolving recharge patterns, all of which require models capable of handling complex spatiotemporal variations. By leveraging Fourier transforms to model global features and U-net structures to preserve spatial details, U-FNO is well-suited for approximating flow and transport processes. However, these data-driven methods rely heavily on high-fidelity training data sets, which represent the most time-consuming step in constructing the surrogate model. Despite this initial computational expense, once trained, U-FNO enables near-real-time predictions, making it a powerful tool for ensemble runs for uncertainty quantification and decision making. 

In addition to addressing the computational challenges of modeling spatiotemporal dynamics, it is essential to account for uncertainties that influence predictions and decision making in seawater intrusion studies. To address the inherent uncertainties in heterogeneous subsurface geological systems, inverse modeling and data assimilation are widely applied in seawater intrusion studies. Geological models, constructed from incomplete information, are calibrated using data assimilation based on monitoring data with measurement errors. For instance, Yoon et al. (2017) used pressure data with the Ensemble Kalman Filter (EnKF) to calibrate heterogeneous models for a saline aquifer, while Dodangeh et al. (2022) employed concentration measurements for joint inversion of contaminant sources and hydraulic conductivity in coastal aquifers. Similarly, Goebel et al. (2017) utilized Electrical Resistivity Tomography for inversion in Monterey's coastal region, and Cao et al. (2024) proposed a deep-learning-based data assimilation method to infer non-Gaussian heterogeneous coastal aquifers. 

Each observation data type used in data assimilation presents unique challenges. In situ well measurements, such as pressure and salinity data, are often spatially sparse and prone to noise, which can complicate model calibration and reduce predictive accuracy. Geophysical surveys, while providing spatially distributed information, typically suffer from limited resolution and require advanced processing to integrate with hydrological models effectively. These challenges underscore the need for efficient inversion methods that can combine diverse data sets to enhance model accuracy and reduce uncertainty. 

The Ensemble Smoother with Multiple Data Assimilation (ESMDA) method, developed by Emerick and Reynolds (2013), is a variant of EnKF, and has been widely applied to various subsurface flow problems, including contaminant transport (Zhou et al., 2022), geological carbon storage (Feng et al., 2024; Jiang & Durlofsky, 2024) 

and flow in fractured media (Nan et al., 2024). ESDMA addresses the inconsistency issues inherent in EnKF of simultaneously calibrating model parameters and state variables, offering flexibility in assimilating data from multiple sources. It has demonstrated the capability to assimilate noisy and sparse measurements and can be extended to calibrate geological models for coastal systems, conditioned on observations such as pressure, salinity, and geophysical survey data. However, the computational cost of these inversion processes remains a significant challenge, particularly since a large number of high-fidelity numerical simulations are required to quantify uncertainty. This limitation highlights the need to integrate surrogate models to improve computational efficiency, enabling the application of data assimilation for real-time decision making under uncertainty in large-scale systems. 

This work introduces GeoFUSE, a framework for seawater intrusion modeling that integrates an efficient surrogate model (U-FNO) with geological model parameterization (Principal Component Analysis (PCA)) and data assimilation (ESMDA) to enable rapid predictions and uncertainty quantification. GeoFUSE is designed to accelerate forward modeling, calibrate heterogeneous geological models, and reduce prediction uncertainty. It leverages U-FNO's capability to efficiently capture both global and local features in spatiotemporal dynamics. PCA facilitates dimension reduction and parameterization, while ESDA ensures robust model calibration and uncertainty quantification. Together, these components significantly enhance the framework's scalability and applicability, achieving a computational speedup from days to minutes for uncertainty quantification compared to traditional data assimilation frameworks. 

The framework is applied to a 2D cross-section of the Beaver Creek tidal stream-floodplain system (Yabusaki et al., 2020), which serves as a representative case to assess the effects of tidal dynamics and the potential impacts of sea level rise on coastal systems. By addressing these key modeling and computational challenges, this study advances hydrogeology by providing a scalable and adaptable tool for real-time uncertainty quantification and effective seawater intrusion management in coastal environments under climate change pressures. 

# 2. Methodology

In this work, we apply U-FNO for rapid spatio-temporal flow predictions, while ESDMA is integrated conditioned on observational data to calibrate geological models, thereby reducing computational costs in seawater intrusion modeling and improving predictive accuracy for heterogeneous geological models. This combined framework, referred to as GeoFUSE (explained further in Section 2.3), is applied to a 2D cross-section of the Beaver Creek tidal stream-floodplain system (Yabusaki et al., 2020). The U-FNO surrogate is trained on the simulation results of 2D multi-Gaussian permeability realizations. 

The Beaver Creek model was developed by Yabusaki et al. (2020), who investigated the effects of tidal restoration on floodplain inundation and salinization by modeling subsurface flow and transport. Their study focused on the dynamics of a first-order tidal stream system, aiming to clarify the interactions between freshwater and seawater, as well as the processes controlling water levels and salinity in the floodplain. The Beaver Creek site is ideal for this study, as it improves our understanding of how tidal influences reshape hydrological and ecological patterns in restored environments. The complexities of tidal effects, salinization, and uncertain geological models make the problem computationally intensive. In the following sections, we describe the Beaver Creek model, surrogate model development, the GeoFUSE data assimilation framework, and performance evaluation in detail. 

# 2.1. Beaver Creek Model and Governing Equations Using PFLOTRAN

The Beaver Creek model from Yabusaki et al. (2020) was developed using PFLOTRAN (Hammond et al., 2014), a computational tool designed to simulate subsurface flow and reactive transport processes in variably saturated porous media. Given these capabilities, PFLOTRAN is particularly useful for studying seawater intrusion as it effectively captures hydrological and biogeochemical dynamics in complex environments such as aquifers and floodplains. By employing advanced numerical techniques to solve flow and transport equations, PFLOTRAN enables researchers to simulate water movement, salinity intrusion, and contaminant transport scenarios. 

Yabusaki et al. (2020) implemented a solute transport model in variably saturated porous media to simulate the Beaver Creek system. The 2D flow and salinity transport simulations were conducted with the PFLOTAN simulator (Hammond et al., 2014). Darcy's and Richards' equations were applied to describe the 2D flow and 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/0d284b0edb9a8766d00e87316950a509b7af268e133aa887d470e4cc7968bf12.jpg)



Figure 1. Simulation setup for the Beaver Creek tidal stream-floodplain system. The model simulates subsurface flow and reactive transport using PFLOTRAN, driven by Dirichlet boundary conditions on the upland and stream, with seepage and no-flow boundary conditions applied to the ground surface and bottom, respectively. The initial simulation spans four years to reach steady-state groundwater conditions, followed by a 20-year seawater intrusion simulation. Three monitoring wells are used for validation throughout the simulation.


transport process, making them well-suited for capturing the dynamics of groundwater flow and salinity intrusion. The governing mass conservation equation is written as 

$$
\frac {\partial}{\partial t} (\phi S \eta) + \nabla \cdot (\eta \mathbf {q}) = Q _ {w}, \tag {1}
$$

where $\phi$ is the porosity [-], $S$ is saturation [-], $\eta$ is the water molar density $[\mathrm{kmol} / \mathrm{m}^3]$ , $\mathbf{q}$ represents the water flux $[\mathrm{m} / \mathrm{s}]$ , and $Q_{w}$ represents the source/ sink term $[\mathrm{kmol} / \mathrm{m}^3 / \mathrm{s}]$ . The Darcy flux $\mathbf{q}$ is defined by 

$$
\mathbf {q} = - \frac {\mathbf {k} k _ {r} (S)}{\mu} \nabla (P - \rho g z), \tag {2}
$$

where $\mathbf{k}$ denotes the intrinsic permeability tensor $[\mathrm{m}^2]$ , $k_r(S)$ denotes the relative permeability [-] (the relationship between $k_{r}$ and $S$ is derived on laboratory experiments), $\mu$ is the viscosity $[\mathrm{Pa}\cdot \mathrm{s}]$ , $P$ is the pressure $[\mathrm{Pa}]$ , $\rho$ is the water density $[\mathrm{kg / m}^3]$ , $g$ is the gravitational field $[\mathrm{m / s}^2]$ , and $z$ is the vertical position [m]. The van Genuchten function is used for the water retention and relative permeability curve, with specific parameters such as a residual saturation of 0.15, $\alpha$ of $2\times 10^{-4}\mathrm{Pa}^{-1}$ , and $\mathrm{m}$ of 0.2908. 

For the seawater intrusion model, the reactive transport equation for salt mass considering advection and diffusion is written as 

$$
\frac {\partial \phi c}{\partial t} = \nabla \cdot (\phi \mathbf {D} \nabla c) - \nabla \cdot \left(\frac {\mathbf {q} c}{S}\right) + Q _ {r}, \tag {3}
$$

where $c$ is the contaminant concentration $[\mathrm{kg} / \mathrm{m}^3]$ , $\mathbf{D}$ denotes the diffusion coefficient $[\mathrm{m}^2 /\mathrm{s}]$ , and $Q_{r}$ is the source/ sink term of salinity $[\mathrm{kg} / \mathrm{m}^3 /\mathrm{s}]$ . 

The system is a 2D cross-section from the upland to the stream with the same dimensions and elevation as the cross-section described in Yabusaki et al. (2020). The flow model has dimensions of $84\mathrm{m}\times 4\mathrm{m}$ and is defined on a grid with $28\times 40$ cells. As shown in Figure 1, the flow system is driven by Dirichlet pressure boundary conditions on the upland and stream sides. The stream boundary condition is time-varying, updated every $15\mathrm{min}$ using observed stage data from Beaver Creek to capture tidal influences. The upland pressure is similarly updated every $30\mathrm{min}$ based on observed water table elevations. In contrast, a seepage boundary condition is applied to the ground surface and a no-flow boundary condition at the bottom. The source of salinity is the tidal stream, with the boundary conditions set based on 1-year observations from hillslope wells and stream data (Yabusaki et al., 2020). For more details on the model, please refer to Yabusaki et al. (2020). 

Compared to the homogeneous case in Yabusaki et al. (2020), this work simulates a more complicated heterogeneous field in this work. Figure 2 presents three random realizations of log-permeability, which are generated using sequential Gaussian simulation with SGeMS (Remy et al., 2009). The correlation lengths $l_{x}$ and $l_{z}$ are set to 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/93ab059c24f16b4a5696a3c541156b10ea8c60bfe5691d87b981544de97ec937.jpg)



(a) Prior realization 1


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/b3d8f16f8baca7087ed84fd402f9449c51f2142b1dbffeb43155e3253d432a29.jpg)



(b) Prior realization 2


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/140f5c1e98e439e68e03edc5cf065c70dbc48b5321ce83517d9c230c88f0fc27.jpg)



(c) Prior realization 3



Figure 2. Log-permeability samples of three prior geomodels for PFLOTRAN simulation. Realization in (a) corresponds to the "true" model used for data assimilation in Section 3.


5 and 5 grids, respectively. Both permeability and porosity are treated as uncertain in this work. Porosity is assumed to share the same spatial distribution pattern as permeability, simplifying the model while preserving the commonly observed relationship between these properties in geological formations. The mean and standard deviation of log-permeability are set to 4.5 and 1, respectively, while those of porosity are 0.5 and 0.05. Horizontal permeability is assumed to be equal to vertical permeability following Yabusaki et al. (2020). The Gaussian field serves as the input for the surrogate model. The other parameters are set according to Yabusaki et al. (2020). The model in Figure 2a is used as the "true" model for data assimilation in Section 3. 

The model is initially simulated for 4 years using annual observations to spin up the system to a dynamic steady state of groundwater levels, saturation, and total mass. After the spin-up period, the simulation represents the initial freshwater conditions before seawater intrusion, which is then modeled over 7,260 days ( $\sim 20$ years). Monitoring wells, as shown in Figure 1, are placed in the same locations as in (Yabusaki et al., 2020) for model calibration and validation. 

# 2.2. Surrogate Model Development Using U-FNO

To efficiently address the uncertainty quantification and decision-making challenges in subsurface flow systems, it is necessary to discretize and solve Equations 1-3 thousands to millions of times, which can be computationally prohibitive. To overcome this challenge, we develop a deep-learning-based surrogate model, U-FNO, to approximate the flow and transport processes for various permeability and porosity fields under consistent boundary conditions. The flow simulation process is expressed as 

$$
\mathbf {d} = [ \mathbf {P}, \mathbf {c} ] = f (\mathbf {m}), \tag {4}
$$

where $\mathbf{m} \in \mathbb{R}^{n_c}$ denotes the geological model parameters (the permeability values in each cell, with $n_c = n_x \times n_z$ as the total number of cells, and $n_x$ and $n_z$ denoting the number of cells in the 2D x-z domain), $f$ is the flow and transport simulation process, and $\mathbf{d}$ represents the dynamic states of pressure $\mathbf{P} \in \mathbb{R}^{n_c \times n_t}$ and salinity $\mathbf{c} \in \mathbb{R}^{n_c \times n_t}$ in each cell over $n_t$ time steps. 

The forward process can be approximated by a surrogate model as 

$$
\mathbf {d} \approx \hat {\mathbf {d}} = [ \hat {\mathbf {P}}, \hat {\mathbf {c}} ] = \hat {f} (\mathbf {m}, \theta), \tag {5}
$$

where $\hat{\mathbf{d}}\in \mathbb{R}^{2n_c\times n_t}$ represents the approximate flow responses, $\hat{f}$ denotes the surrogate model, and $\pmb{\theta}$ represents the parameters of the neural networks. 

In this work, we apply the U-FNO framework proposed by Wen et al. (2022). The U-FNO architecture is modified based on the FNO (Li et al., 2020), incorporating a U-Net appended to the Fourier layer to improve prediction accuracy. U-FNO is designed to perform infinite-dimensional input-output mapping. The architecture of U-FNO used in this work is presented in Figure 3. The geomodel input $\mathbf{m}$ is discretized on the 2D domain $\mathbf{x}$ and is repeated $n_t$ times as the function input $m(\mathbf{x},t)$ for the networks. The input $m(\mathbf{x},t)$ is then lifted to a higher-dimensional output $\nu_0(\mathbf{x},t)$ through fully connected neural networks $P(\cdot)$ . Multiple iterative Fourier layers and U-Fourier layers are then applied to capture the spatio-temporal features of flow states. Another fully connected layer $Q(\cdot)$ is applied in the end to map the U-Fourier layer output to surrogate model output $d(\mathbf{x},t)$ . 

In each Fourier layer $i, i = 1,\dots,L$ , the Fast Fourier Transform is applied to the previous layer output $\nu_{i-1}(\mathbf{x},t)$ to generate Fourier domain representation $\mathcal{F}(\nu_{i-1})$ and capture the latent features. A linear transformation $\mathcal{R}(\cdot)$ is then applied, followed by the inverse Fourier transform $\mathcal{F}^{-1}(\cdot)$ to map the Fourier domain back to the spatiotemporal domain. Additionally, a linear transform $W(\cdot)$ is applied directly to the function space $\nu_{i-1}(\mathbf{x},t)$ and added to the output. The overall transformation process is written as 

$$
v _ {i} (\mathbf {x}, t) = \sigma \left(\mathcal {F} ^ {- 1} \left(\mathcal {R} \cdot \mathcal {F} \left(v _ {i - 1}\right)\right) (\mathbf {x}, t) + W \left(v _ {i - 1} (\mathbf {x}, t)\right)\right), \tag {6}
$$

where $\sigma$ denotes the activation function, $L$ is the number of Fourier layer used in U-FNO. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/df5a9f3ba1dc8cb19e98810750df1fb86b377d3891f96ae8746d06011b99de52.jpg)



Figure 3. Schematic of U-net Fourier neural operator, modified based on Wen et al. (2022).


The Fourier transform in the Fourier layers efficiently captures global dependencies in the input data by representing it in the frequency domain. After $L$ Fourier layers, K U-Fourier layers are applied. Each Fourier layer integrates a U-Net, which preserves spatial locality. This design enables U-Fourier layers to combine the global feature extraction capabilities of Fourier transforms with the local feature-preserving strengths of U-Net. This combination is effective for addressing spatio-temporal problems by leveraging both global and local information. The output $\nu_{i}(\mathbf{x},t)$ of U-Fourier layer is expressed as 

$$
v _ {i} (\mathbf {x}, t) = \sigma \left(\mathcal {F} ^ {- 1} \left(\mathcal {R} \cdot \mathcal {P} \left(v _ {i - 1}\right)\right) (\mathbf {x}, t) + U \left(v _ {i - 1} (\mathbf {x}, t)\right) + W \left(v _ {i - 1} (\mathbf {x}, t)\right)\right), \tag {7}
$$

for $i = L + 1, \dots, L + K$ . The U-FNO architecture is written as 

$$
m (\mathbf {x}, t) \rightarrow v _ {0} = P (m (\mathbf {x}, t)) \rightarrow \dots \rightarrow v _ {L} (\mathbf {x}, t) \rightarrow v _ {L + K} (\mathbf {x}, t) \rightarrow Q (v _ {L + K}) \rightarrow d (\mathbf {x}, t). \tag {8}
$$

Please refer to Wen et al. (2022) for more details on U-FNO. 

The training objective is to minimize the difference between the flow simulation output with the surrogate predictions from U-FNO. The minimization process of U-FNO parameters $\pmb{\theta}$ is described as 

$$
\boldsymbol {\theta} = \arg \min  _ {\boldsymbol {\theta}} \frac {1}{n _ {s m p}} \frac {1}{n _ {t}} \sum_ {i = 1} ^ {n _ {s m p}} \sum_ {i = 1} ^ {n _ {t}} \| \mathbf {d} _ {i} ^ {t} - \hat {\mathbf {d}} _ {i} ^ {t} \| _ {2} ^ {2} + \lambda \| \mathbf {d} _ {i} ^ {\text {a c t i v e}, t} - \hat {\mathbf {d}} _ {i} ^ {\text {a c t i v e}, t} \| _ {2} ^ {2}, \tag {9}
$$

where $n_{smp}$ is the number of training samples, $\lambda$ is the extra weight applied to the data in the active cells $\mathbf{d}^{active}$ . These active cells are determined based on the digital elevation model for the 2D vertical cross-section. The adaptive moment estimation in (Kingma & Ba, 2014) is applied to conduct the minimization process. The U-FNO model consists of 126,409,433 parameters. The initial learning rate is set to 0.001 and decays every 4 steps with a reduction rate of 0.85. The model is trained for 200 epochs with a batch size of 4 for both pressure and salinity predictions. 

# 2.3. GeoFUSE: Data Assimilation Framework Utilizing ESMDA With Parameterization

To improve flow prediction accuracy, we apply data assimilation to calibrate the geological model, employing the GeoFUSE framework (Geological Forecasting using Surrogates and ESMDA). GeoFUSE integrates PCA for dimension reduction, the U-FNO surrogate model for high-fidelity flow prediction, and the ESMDA for iterative parameter calibration. This combination enables efficient model calibration, improving prediction accuracy while reducing uncertainty. A Bayesian framework is employed within the data assimilation process to generate posterior probability distributions. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/46a7af09ccea100cb11c393ac8ce41a96cb3d159c62c9ec84fcfbf77780f4ae4.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/570a15f73f3327a38fefab53034f9307799233c81fb28ce0e8f11eef0b96b13d.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/b252cd40e060b3433d183ff86fcf33cfed454af8b46914ec40dfbd5d06fba6d0.jpg)



Figure 4. Workflow of the GeoFUSE framework for data assimilation.


In practical applications, monitoring data is collected from wells or geophysical observations. For synthetic cases like ours, the observed data is generated by adding random noise to a synthetic "true" model (Figure 2a) as follows 

$$
\mathbf {d} _ {\text {o b s}} = f (\mathbf {m}) + \epsilon , \tag {10}
$$

where $\epsilon$ is the measurement error. When no structural bias is considered, the measurement error $\pmb{\epsilon}$ is assumed to be sampled from Gaussian distribution $N(\mathbf{0},C_D)$ , where $C_D$ denotes the error covariance matrix. The posterior probability density function of model parameters $\mathbf{m}$ conditioned to the observation $\mathbf{d}_{\mathrm{obs}}$ using Bayesian framework is given by 

$$
p (\mathbf {m} | \mathbf {d} _ {\mathrm {o b s}}) = \frac {p (\mathbf {m}) p \left(\mathbf {d} _ {\mathrm {o b s}} \mid \mathbf {m}\right)}{p \left(\mathbf {d} _ {\mathrm {o b s}}\right)} \propto p (\mathbf {m}) p \left(\mathbf {d} _ {\mathrm {o b s}} \mid \mathbf {m}\right), \tag {11}
$$

where $p(\mathbf{m})$ is the prior distribution of model parameters, $p(\mathbf{d}_{\mathrm{obs}}|\mathbf{m})$ is the likelihood function, and $p(\mathbf{d}_{\mathrm{obs}})$ is a normalization factor that can be ignored. 

Within the GeoFUSE framework as shown in Figure 4, ESMDA (Emerick & Reynolds, 2013) is applied to sample posterior models, as illustrated in Equation 11. Parameterization is essential for reducing the dimension of high-dimensional geological models while preserving key geological features. Various parameterization methods have been developed, including PCA-based approaches such as O-PCA (Vo & Durlofsky, 2014) and CNN-PCA (Liu et al., 2019), as well as deep learning-based methods like variational autoencoders (Laloy et al., 2017) and generative adversarial networks (Laloy et al., 2018). In this work, we consider a 2D Gaussian geomodel. PCA is suitable for this scenario, and it also aligns with the Gaussian assumption of the ESMDA framework, ensuring consistency between the parameterization and the data assimilation method. The 2D geomodel can be generated from $\mathbf{m} \approx \mathbf{m}_{\mathrm{PCA}}(\boldsymbol{\xi}) = \Phi \boldsymbol{\xi} + \bar{\mathbf{m}}$ , where $\boldsymbol{\xi} \in \mathbb{R}^{n_l}$ denotes the latent variables, $\Phi$ denotes the basis matrix generated from singular value decomposition, and $\bar{\mathbf{m}}$ is the mean value of model parameters. Using U-FNO as a surrogate model, the flow responses can be generated from $\hat{f}(\mathbf{m}_{\mathrm{PCA}}(\boldsymbol{\xi}))$ . 

In the GeoFuse data assimilation framework, the latent variables $\pmb{\xi}$ are updated using 

$$
\boldsymbol {\xi} _ {i} ^ {k + 1} = \boldsymbol {\xi} _ {i} ^ {k} + C _ {\xi \mathbf {d}} ^ {k} \left(C _ {\mathbf {d}} ^ {k} + \alpha_ {k} C _ {D}\right) ^ {- 1} \left(\mathbf {d} _ {\text {o b s}} + \sqrt {\alpha_ {k}} \mathbf {e} _ {i} ^ {k} - \hat {f} \left(\mathbf {m} _ {\mathrm {P C A}} \left(\boldsymbol {\xi} _ {i} ^ {k}\right)\right)\right), \tag {12}
$$


Table 1 Architecture of U-Net Fourier Neural Operator


<table><tr><td>Network</td><td>Layer</td><td>Output</td></tr><tr><td>Input</td><td></td><td>(40, 28, 243, 1)</td></tr><tr><td>Padding</td><td>Padding</td><td>(40, 32, 248, 36)</td></tr><tr><td>Lifting</td><td>Linear</td><td>(40, 32, 248, 36)</td></tr><tr><td>Fourier layer 1</td><td>Fourier3d/Conv1d/Add/ReLU</td><td>(40, 32, 248, 36)</td></tr><tr><td>Fourier layer 2</td><td>Fourier3d/Conv1d/Add/ReLU</td><td>(40, 32, 248, 36)</td></tr><tr><td>Fourier layer 3</td><td>Fourier3d/Conv1d/Add/ReLU</td><td>(40, 32, 248, 36)</td></tr><tr><td>U-Fourier layer 1</td><td>Fourier3d/Conv1d/UNet3d/Add/ReLU</td><td>(40, 32, 248, 36)</td></tr><tr><td>U-Fourier layer 2</td><td>Fourier3d/Conv1d/UNet3d/Add/ReLU</td><td>(40, 32, 248, 36)</td></tr><tr><td>U-Fourier layer 3</td><td>Fourier3d/Conv1d/UNet3d/Add/ReLU</td><td>(40, 32, 248, 36)</td></tr><tr><td>Projection 1</td><td>Linear</td><td>(40, 32, 248, 128)</td></tr><tr><td>Projection 2</td><td>Linear</td><td>(40, 32, 248, 1)</td></tr><tr><td>Depadding</td><td></td><td>(40, 28, 243, 1)</td></tr></table>

for $k = 1,\dots ,N_{a}$ and $i = 1,\ldots ,N_r$ , where $N_{a}$ is the number of data assimilation steps, and $N_{r}$ is the number of ensemble realizations. In this work, we set $N_{r} = 400$ and $N_{a} = 4$ , and the inflation coefficients $\alpha_{k}$ are set to 4. These values are determined based on prior experience and from Jiang and Durlofsky (2023); Jiang and Durlofsky (2024). And $C_{\xi \mathbf{d}}$ is the cross-covariance of latent variables $\pmb{\xi}$ and data variables $\mathbf{d}$ , and $C_\mathrm{d}$ is the data covariance matrix. These covariance matrices are updated at each assimilation step, corresponding to the updated ensemble. Random noise $\mathbf{e}$ , sampled from a Gaussian distribution $N(\mathbf{0},C_D)$ , is added in each iteration for mismatch calculation. After all assimilation steps are completed, the posterior models $\mathbf{m}_{\mathrm{post}}$ are generated using PCA on the posterior latent variables $\pmb{\xi}_{\mathrm{post}}$ , and the posterior predictions $\mathbf{d}_{\mathrm{post}}$ are generated using U-FNO on the posterior models. 

Figure 4 presents the GeoFUSE framework for data assimilation in the seawater intrusion problem. First, latent variables $\pmb{\xi}$ are sampled from a Gaussian distribution $N(\mathbf{0},I)$ to generate a prior ensemble with $N_{r}$ samples. PCA is then applied to the latent variables $\pmb{\xi}$ to generate prior geomodels $\mathbf{m}$ . The surrogate model is then applied to generate flow responses $\mathbf{d}$ . ESMDA is then performed, conditioned on the observations $\mathbf{d}_{\mathrm{obs}}$ , to calibrate the latent variables $\pmb{\xi}$ . In each iteration, PCA and U-FNO are applied to generate pressure and salinity data that match the observations. After $N_{a}$ iterations, we generate posterior models $\mathbf{m}_{\mathrm{post}}$ and posterior predictions $\mathbf{d}_{\mathrm{post}}$ . 

# 3. Results

The following section presents the prediction results, focusing on the performance of the U-FNO surrogate model, comparisons with PFLOTAN simulations, and the model calibration and uncertainty reduction achieved through the GeoFUSE framework. These results highlight improvements in computational efficiency and predictive accuracy. 

# 3.1. Surrogate Model (U-FNO) Training and Computational Efficiency

We simulate 1,600 prior realizations to collect pressure and salinity data at 243 time steps, with measurements taken every 30 days. Of these, 1,500 realizations are used to train the U-FNO-based surrogate model, while the remaining 100 are reserved for evaluating its predictive performance. The U-FNO architecture, comprising over 126 million parameters, is employed to train separate models for pressure and salinity outputs (Table 1). 

A full PFLOTTRAN forward simulation required approximately 1.5 hr with one CPU. The training process, conducted on a single Nvidia Tesla A100 GPU, takes 6.5 hr over 200 epochs for each network. The U-FNO surrogate model predictions are computed in just 0.015 s, resulting in a computational speedup of around 360,000 times per inference. While the training process is computationally intensive, it is a one-time cost. After training, the model enables real-time predictions for various heterogeneous fields and facilitates tasks such as uncertainty quantification and optimization. 


Table 2 Summary of Mean Absolute Error and $R^2$ Scores for U-Net Fourier Neural Operator and U-Net


<table><tr><td></td><td>MAE (pressure - Pa)</td><td>MAE (salinity - PSU)</td><td>R2scores (pressure)</td><td>R2scores (salinity)</td></tr><tr><td>U-Net</td><td>36.70</td><td>0.1475</td><td>0.9466</td><td>0.9921</td></tr><tr><td>U-FNO</td><td>19.95</td><td>0.0611</td><td>0.9811</td><td>0.9955</td></tr></table>

It is important to note that the reported 360,000x speed-up is based on the specific resolution of the 2D PFLOTTRAN simulation model used in this study ( $28 \times 40$ grid cells) over a 20-year simulation period. The actual speed-up factor may vary depending on the resolution of the numerical model and the scale of the problem. For coarser grids, the relative speed-up may be smaller, while for finer grids, the speed-up could become even more pronounced due to the higher computational cost of traditional numerical methods. 

For tasks requiring ensemble simulations, such as uncertainty quantification, or optimization, the computational cost is particularly significant. Traditional methods require thousands to millions of realizations, resulting in runtimes spanning days to weeks. In contrast, once trained, the U-FNO surrogate model drastically reduces the computational cost, enabling these ensemble-based tasks to be completed in seconds to minutes. As demonstrated in Section 4, this substantial reduction makes the U-FNO model an attractive option for real-time decision-making and large-scale uncertainty quantification. 

Despite its advantages, the surrogate model approach has limitations. The initial training phase requires substantial computational resources. Furthermore, the accuracy of the surrogate model depends heavily on the representativeness of the training data. Careful design of the training data set is crucial to ensure it captures the full range of relevant scenarios, including extreme or rare events that may not be well-represented in the prior distribution. Incorporating advanced techniques such as adaptive sampling or transfer learning could further improve the model's robustness and efficiency, particularly in data-scarce or highly uncertain environments. 

# 3.2. Comparisons of Surrogate Predictions and PFLOTRAN Simulations

To assess the predictive accuracy of the U-FNO surrogate model, we compare its results with the PFLOTTRAN simulations and a U-Net architecture as a benchmark. The U-Net architecture consists of four 3D convolutional layers with batch normalization and LeakyReLU activations in the encoder, followed by four transposed convolutional layers with LeakyReLU activations in the decoder, and an output convolutional layer for final prediction. Both models use the same loss function and are trained to predict spatio-temporal pressure and salinity responses. Training the U-Net takes approximately 1.7 GPU hr on a single Nvidia Tesla A100 GPU, which is faster than U-FNO, primarily due to its smaller size (approximately 1 million parameters vs. approximately 126 million for U-FNO). Inference with U-Net is also slightly faster, taking $0.003\mathrm{s}$ per realization versus $0.015\mathrm{s}$ for U-FNO. However, U-FNO offers significantly higher predictive accuracy. 

The mean absolute error (MAE) and $R^2$ scores are calculated for both quantities, as summarized in Table 2. The evaluation is based on 100 test samples. For pressure, the U-FNO model achieves an MAE of $19.95\mathrm{Pa}$ , outperforming the U-Net model, which has an MAE of $36.70\mathrm{Pa}$ . Similarly, the $R^2$ score for pressure improves from 0.9466 with U-Net to 0.9811 with U-FNO, demonstrating better agreement with the PFLOTTRAN simulation results. For salinity, U-FNO also exhibits superior performance with an MAE of 0.0611 PSU compared to 0.1475 PSU for U-Net. The $R^2$ score for salinity increases from 0.9921 for U-Net to 0.9955 for U-FNO. These results highlight U-FNO's ability to capture both spatial and temporal dynamics more accurately than U-Net. 

The spatial and temporal distribution of salinity is then presented. Figures 5 and 6 demonstrate the close agreement between the predicted and simulated salinity distributions over time and across multiple realizations in Figure 2. The top row presents PFLOTTRAN results, the middle row shows U-FNO predictions, and the bottom row presents the absolute errors between the two. The comparisons are made for three key time points: 1,050 days, representing the early-stage (approximately 3 years), 3,570 days, marking the mid-stage (approximately 10 years), and 7,170 days, indicating the late-stage (approximately 20 years), clearly illustrating the salinity dynamics over the 20-year period. As shown in Figure 5, the U-FNO model effectively captures both the temporal and spatial dynamics of salinity. The absolute error for this realization falls in the middle range of the 100 test samples, demonstrating the model's robustness in approximating complex flow and transport processes. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/5d0218ca6cda906726ecb93abb7de326a3b42d63bd1401bc2c5e63e235a7c663.jpg)



(a) Simulation (1050 days)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/b5163ea836c4cd054386917b8ab0249a9f4034235a43f2c1043ce1edf2cff30c.jpg)



(b) Simulation (3570 days)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/1267e9c6dde6c9cdbc8811f5f3395790313db4d59bc60c504544c62c61a23f85.jpg)



(c) Simulation (7170 days)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/4a90e0b3208f48b2c7ceba7bb07c6e4960629b5a0f2661e84b2e79ae67367407.jpg)



(d) Surrogate (1050 days)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/2ae231e87790cc0fc9ba26502a02696ce73445616a65cafbe942ae4f5212a131.jpg)



(e) Surrogate (3570 days)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/1c5f905f36d9124d9d9d66334516957c70eb29f3a3eec4c134311f02bda3d9a3.jpg)



(f) Surrogate (7170 days)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/963b91629e1db7d7f3be42290c6e8963dc6d0d2ae94aea3c27e7ba75fccd2324.jpg)



(g) Error (1050 days)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/995a7b7136e585257ace61577362f8f9db3c51777de32e9c44b8d9f99ab3decc.jpg)



(h) Error (3570 days)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/31d3311f8a9e7b02d7423d7e493f36f0cb3af0a32ed31cf6f9c4e7bd135c7846.jpg)



(i) Error (7170 days)



Figure 5. Salinity along the cross-section for flow simulation (top row), the surrogate model (middle row), and the absolute error of predictions (bottom row) at 1,050 days (early stage), 3,570 days (mid stage), and 7,170 days (late stage) for the prior realization one in Figure 2a.


Figure 6 presents the variability in salinity plume size and shape across three different permeability realizations. This variability highlights the challenges of modeling heterogeneous systems, yet U-FNO successfully replicates these dynamics. The surrogate model consistently achieves high accuracy in its predictions, with the errors between U-FNO and PFLOTRAN being notably small, as shown in the bottom rows depicting the absolute errors. 

In addition to salinity distribution, Figure 7 compares salinity accumulation between the U-FNO surrogate predictions and PFLOTRAN simulations for 100 test realizations. The results show the 10th, 50th, and 90th percentiles $(\mathrm{P}_{10}, \mathrm{P}_{50}$ , and $\mathrm{P}_{90})$ over a period of 7,260 days. The black curves represent the PFLOTRAN results, while the blue dashed curves represent the U-FNO predictions. Over the 20-year period, the consistent increase in salinity accumulation and the close agreement between the surrogate model and full-scale simulations demonstrate the accuracy of U-FNO in approximating these long-term cumulative effects. 

# 4. Uncertainty Reduction Through GeoFuse: Data Assimilation and Model Calibration

In the data assimilation process, pressure and salinity data are collected from three monitors at the locations shown as the black dots (18 monitoring locations in total) in Figure 1. Data are collected monthly for the first five years, resulting in 2,160 observations. To simulate realistic environmental conditions, Gaussian noise is added to the flow simulation results. We add Gaussian noise to the flow simulation results for the "true" model in Figure 2a. The standard deviation for the water level is set to $0.005\mathrm{m}$ , and for salinity, it is set to 0.2. 

GeoFUSE effectively handles the high-dimensional geomodel parameters (permeability in each grid block) by reducing their dimension and enabling efficient parameter updates, with the latent dimension after PCA set to 642 based on energy criteria. The GeoFUSE framework applies ESMDA to assimilate observations over $N_{a} = 4$ steps and calibrate the geological models. The data assimilation process results in more accurate predictions throughout the 20-year simulation period, conditioned on measurements from monitoring wells. The GeoFUSE framework 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/e109d2e07b36d44258b8033c68b8800fe43d43bb4227d51708b4310a2f2edb9a.jpg)



(a) Realization 1 (sim)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/5aa873ab7df631eb44dde3ef7957e10767ff571ad4d0e800a425430dd4d2d6a0.jpg)



(b) Realization 2 (sim)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/648c632113c8c61c8031e66888b971480f96ac09d8af58e9c5a2e0b05301f901.jpg)



(c) Realization 3 (sim)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/e4e47dfb170cba57970bef00bfe8e419aca14fe85ad64332afc9154d1f26e6d9.jpg)



(d) Realization 1 (surr)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/41bf0459da7e75d3cfca9db2c5cfce94d18ac18158475cc7ba8cb5ef2ebf3610.jpg)



(e) Realization 2 (surr)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/ca24c9130ff2178fe0efbeb24b80eddaad8daf9aabbcd9849eb06f1527fedb1d.jpg)



(f) Realization 3 (surr)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/8f78ba8a9250b07235542d771a0424955d341203b195846a6e14294320a46bdc.jpg)



(g) Realization 1 (error)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/78ed1ef37bbd3f29aa2c9dfccf0c1e22fb176d69548625f286029ddddaca598c.jpg)



(h) Realization 2 (error)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/db3530979d4e03d9c2562a3a61f587f35aea9c45b83f715174055586a2e77bdb.jpg)



(i) Realization 3 (error)



Figure 6. Salinity along the cross-section for flow simulation (top row), the surrogate model (middle row), and the absolute error of predictions (bottom row) for the three prior realizations in Figure 2. Results are for flow results at 7,260 days (late stage).


significantly reduces the computational costs while calibrating geological models and improving prediction accuracy for managing complicated subsurface environments. 

Figure 8 shows the prior and posterior means and standard deviations of log-permeability. The prior models follow a Gaussian distribution, with the prior means close to the mean value of 4.5 and standard deviations near 1. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/a477750bbf28e60658769b38319dd87295145a8d3460b89e22b92b674cd4a796.jpg)



Figure 7. Comparison of salinity accumulation from simulation results (black curves) and from surrogate results (blue dashed curves). Lower, middle and upper curves are $\mathrm{P}_{10}$ , $\mathrm{P}_{50}$ , and $\mathrm{P}_{90}$ results.


The posterior means of the log-permeability parameters, calibrated by GeoFUSE, closely align with the true geological model. The posterior models demonstrate substantial uncertainty reduction compared to the prior models, particularly in regions near the stream with high permeability. Additionally, the standard deviations of the posterior models are significantly reduced in areas of high permeability, indicating a marked decrease in uncertainty. These improvements highlight the effectiveness of the GeoFUSE framework in calibrating the geological model. 

Results for salinity at the land surface of well 2 and salinity accumulation are shown in Figure 9. Salinity accumulation refers to the total salinity in the entire region. The gray shaded area shows the $\mathrm{P}_{10} - \mathrm{P}_{90}$ range of the prior. The black curves show the $\mathrm{P}_{10}, \mathrm{P}_{50}$ , and $\mathrm{P}_{90}$ posterior results. The red dots show the observations, including random error, and the red curves show the true flow responses. Significant uncertainty reduction is achieved for both salinity at the well and salinity accumulation. Notably, even when the true salinity values fall outside the prior range, the posterior results still show substantial uncertainty reduction. These findings demonstrate the effectiveness of GeoFUSE in improving the accuracy and reliability of salinity predictions over the 20-year simulation period. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/a03bde89e46c14e9b2dea0bde837c158536e38e7bad1a3d65ca9d71816472681.jpg)



(a) Mean of prior models


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/6713eb4546f7c1e6aa9c6a726097b36792cb54f48a13dfd52d7bebee31a39210.jpg)



(b) Std of prior models


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/172a69ff7bb0f0e87be0c6c89e2a2ca6af407653a22cdb3b7a1baed6be504d14.jpg)



(c) Mean of posterior models


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/dc061fa6aa61929f4284fdd208fbf1119c66c4cae52ffa185880f6ee69043f74.jpg)



(d) Std of posterior models



Figure 8. Prior and posterior mean and standard deviation for geological models.


The clustering analysis using the K-means and K-medoids methods allows for generating representative salinity fields from both prior and posterior models. The K-means method is first applied to generate five clusters, and K-medoids is then used to select the center for each cluster. Figure 10 depicts the salinity fields from five representative clusters, showing how the posterior models more accurately capture the size and shape of the salinity plumes compared to the prior models. After applying GeoFUSE, the posterior models closely resemble the true salinity distributions, particularly in capturing larger and more distinct salinity plumes. This further demonstrates GeoFUSE's capability to reduce uncertainty in the spatial distributions of state variables and effectively improve predictive accuracy. 

A comparison of GeoFuse with traditional ESDMA is conducted in this section to further validate its efficiency and computational cost advantages. In the traditional ESDMA workflow, the input parameters, $\mathbf{m}$ are updated directly, conditioned on the observations, using 

$$
\mathbf {m} _ {i} ^ {k + 1} = \mathbf {m} _ {i} ^ {k} + C _ {\mathbf {m d}} ^ {k} \left(C _ {\mathbf {d}} ^ {k} + \alpha_ {k} C _ {D}\right) ^ {- 1} \left(\mathbf {d} _ {\text {o b s}} + \sqrt {\alpha_ {k}} \mathbf {e} _ {i} ^ {k} - \hat {f} \left(\mathbf {m} _ {i} ^ {k}\right)\right), \tag {13}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/7f75760c6e4a4fb2e2b14d516495c897879b7b4a758f4af7d120ba63bc3de627.jpg)



(a) Salinity at well 2


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/76879fc9d9c45577b4b34566e1e7ba20154335d7aa26e14a21028ef9160f39af.jpg)



(b) Salinity accumulation



Figure 9. Prior and posterior statistics for salinity at well 2, and salinity accumulation for "true" model. Lower, middle and upper curves are $\mathrm{P}_{10}$ , $\mathrm{P}_{50}$ , and $\mathrm{P}_{90}$ results.


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/ca26965bb609f490f3ddc26a6805da3fc086ae9cf8401d3d914b581bc6f72dc0.jpg)



(a) Realization 1


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/66af15c41c6372e66e1474830b6e93c51022fca57b4dd5a9c65a1bff8d6d0b50.jpg)



(b) Realization 1


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/a2bebf7a82c0e39cfe9cae8b761a8e50b1c7702582ca874601b4b29460be41cc.jpg)



(c) Realization 2


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/f419cf9cc4844132485433b4c482f4fc15f2715f3e74048faffeb7f0a7ab4025.jpg)



(d) Realization 2


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/c32c492d90347c338af0dd2533f1eb5ef68291033c8c13145d69493deb740de6.jpg)



(e) Realization 3


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/826eeecb7a1db9ed1161e758f74f5bee334185b6daa6740dc78618bb0469f598.jpg)



(f) Realization 3


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/e6d098eb4aecc3b8c5f00e14e5379c8cde74c4f9190c4ae1c7f66cbe87cd0213.jpg)



(g) Realization 4


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/8b7201f564b2dec4f3e5a40b9608d55abbb4ea5d5ad235219ab1bc7e8c9d3219.jpg)



(h) Realization 4


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/c6be0530c1e4929b47a1fb17ceb2d90ad21b8326661eec91e00bd03de10febd8.jpg)



(i) Realization 5


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/6bc45a91-dc54-4333-b962-b072a4237cf9/65718d66b30a0863ba008aca2d4b7d5b68172d6c62a6b2cdfb334e698ad50de8.jpg)



(j) Realization 5



Figure 10. Representative prior (left column) and posterior (right column) salinity fields for true model 1 at 7,260 days. True salinity field for this case shown in Figure 6a.


where $C_{\mathbf{md}}$ represents the cross-covariance between input variables $\mathbf{m}$ and data variables $\mathbf{d}$ . The traditional ESMDA process requires $400 \times 4 = 1600$ simulations runs in total. Sequentially running four iterations of data assimilation using PFLOTTRAN takes approximately 6 hr on 100 CPUs. The majority of this computational cost is from the simulation process, while the time required for variable updates during assimilation is negligible in comparison. 

In contrast, the GeoFUSE framework completes the same task in approximately 5 min using one GPU. Although the training cost of the surrogate model (1,500 simulations and 6.5 GPU hr) is comparable to a single ESDMA run 

with 1,600 simulations, GeoFUSE becomes significantly more efficient in more demanding workflows. For instance, increasing the number of ensemble realizations, iterations, or using posterior sampling methods like Markov chain Monte Carlo would drastically increase computational costs, which GeoFUSE avoids. Additionally, once trained, the surrogate enables real-time assimilation and rapid updates without retraining, even when new observations or measurement errors are introduced. This highlights the significant computational efficiency and adaptability of the GeoFUSE framework compared to traditional approaches, making it a practical solution for real-time decision making and uncertainty quantification. 

We then quantify the performance of both traditional ESDMA and GeoFUSE using several key metrics. First, we calculate the Normalized Root Mean Square Error (NRMSE), defined as $\mathrm{NRMSE} = \sqrt{\frac{1}{N_r}\sum_i(\mathbf{d}_{\mathrm{obs}} - \mathbf{d}_i)^T C_D^{-1}(\mathbf{d}_{\mathrm{obs}} - \mathbf{d}_i)}$ . The NRMSE quantifies how closely the ensemble matches the observed data. For the prior ensemble, the NRMSE is 318.25, indicating a significant initial mismatch with the observation data. After performing data assimilation, the NRMSE is reduced to 86.91 for the traditional ESDMA and 49.43 for GeoFUSE. This demonstrates a substantial reduction in data mismatch following data assimilation, with GeoFUSE achieving better alignment with the observations. PCA for dimension reduction likely improves GeoFUSE's performance by preserving spatial correlations and key geological features, enabling more uncertainty reduction. 

We then provide a comparison of the posterior results for the permeability fields. Figure 8 presents a visual comparison of the prior and posterior mean and standard deviation relative to the true model. To further evaluate these results, we perform a quantitative analysis by calculating the MAE of both the prior and posterior ensembles relative to the true permeability. The MAE for the prior ensemble is 1.11, while the posterior MAE is reduced to 0.78 for traditional ESMDA and further to 0.63 for GeoFUSE. This demonstrates significant uncertainty reduction and improved model calibration achieved through data assimilation. 

Additionally, we conduct a quantitative analysis for the quantities of interest, specifically salinity accumulation after 20 years. The true salt accumulation is 4,440.07 PSU. For the prior ensemble, the mean salinity accumulation is 3,506.23 PSU, with a standard deviation of 436.53 PSU. After data assimilation, the GeoFUSE posterior results yield a mean of 4,290.32 PSU and a standard deviation of 149.46 PSU, which are significantly closer to the true values. By comparison, the traditional ESMDA results produce a mean of 4,235.62 PSU and a standard deviation of 260.35 PSU. These results highlight the substantial uncertainty reduction and improved predictive accuracy achieved with GeoFUSE, particularly in future predictions of salinity accumulation. 

These results collectively highlight the success of the GeoFUSE framework in significantly reducing computational costs, calibrating and reducing the uncertainty of geological models, and providing more reliable predictions of salinity distribution over the 20-year simulation period. 

# 5. Discussion

# 5.1. Surrogate Model Accuracy and Limitations

The development of the U-FNO model represents a significant advancement in computational efficiency and accuracy for subsurface flow simulations. It achieves a remarkable speedup of approximately 360,000 times for Beaver Creek over traditional simulation models using PFLOTTRAN, offering substantial benefits for large-scale simulations where computational resources and time are limited. This efficiency is especially critical for scenarios requiring extensive Monte Carlo sampling for uncertainty quantification. 

However, U-FNO faces challenges in accurately predicting saltwater front movements, as capturing the sharp gradients and nonlinear dynamics associated with the salinity front remains difficult. Additionally, the requirement for a large number of high-fidelity simulation results makes the offline training process computationally expensive. Extending the framework to real-world applications introduces further challenges, such as addressing the inherent complexities of field-scale heterogeneity and integrating sparse, multimodal data sources. 

These challenges are not unique to U-FNO, as other data-driven methods (Mo et al., 2019; Tang et al., 2020) have exhibited similar difficulties when approximating multiphase flow behaviors in heterogeneous systems. Potential improvements include adding extra weights in the loss function for regions near the salinity front or incorporating physical constraints to better capture these dynamic processes. While such approaches were not implemented in 

this study due to the relatively small salinity error observed, they represent promising directions for future research. Furthermore, strategies such as leveraging multi-fidelity data and applying transfer learning, as demonstrated in Jiang and Durlofsky (2023), can significantly reduce training costs and improve scalability. Despite these challenges, U-FNO's overall predictive accuracy remains impressive, making it a transformative tool for large-scale, data-intensive studies. 

# 5.2. Effectiveness of GeoFUSE

The GeoFUSE framework substantially accelerates the subsurface flow modeling and data assimilation process while significantly reducing the uncertainty in geological models and long-term predictions, particularly for seawater intrusion and groundwater management in coastal areas. Within the GeoFUSE framework, PCA is used to reduce the dimension of geological models while preserving essential features, enabling more efficient uncertainty quantification for large-scale Gaussian models. Additionally, the ability of ESMDA to assimilate sparse and noisy data makes the framework both simple and robust for subsurface flow predictions. The results, which show improved salinity distribution predictions over a 20-year simulation period, further highlight the framework's effectiveness in model calibration and uncertainty reduction. 

The current model was trained using a fixed domain and boundary condition setup based on the Beaver Creek site, which may limit direct transferability to other locations. However, the GeoFUSE framework is inherently adaptable to a wide range of hydrogeological settings. It is easily scaled or modified based on the requirements of different systems. For instance, changes in domain size or grid resolution can be accommodated by adjusting the input-output dimensions of the model, ensuring compatibility with new configurations without requiring significant architectural changes. The U-FNO framework also offers flexibility in handling various boundary conditions by incorporating additional input channels. This feature enables the model to account for uncertain scenarios, such as dynamic recharge rates, rising sea levels, or extreme events like storm surges, broadening its applicability to systems influenced by climate variability. 

Ongoing work extends the training data set to include diverse hydrogeological systems across the U.S., with varying topographies and boundary conditions, to improve the generalizability and scalability of the framework. Overall, GeoFUSE provides a transformative approach to subsurface flow simulations and uncertainty quantification in complex coastal environments by accelerating flow and transport simulations, efficiently calibrating geological models, and reducing the uncertainty of future predictions. 

# 5.3. Implications for Seawater Intrusion and Floodplain Management

GeoFUSE provides a powerful tool for decision-makers involved in floodplain management, tidal restoration, and salinity control by providing rapid and accurate predictions and model calibrations. This capability enhances water resource management in the face of rising sea levels and climate change. By offering predictive modeling for salinity intrusion in vulnerable coastal regions, GeoFUSE plays a critical role in broader coastal management efforts. Its ability to deliver timely, accurate insights makes it essential for adaptive management, especially as seawater intrusion intensifies due to climate change. This allows decision-makers to respond swiftly to evolving conditions in coastal aquifers. 

The integration of monitoring data into predictive models, as demonstrated in this study, significantly reduces model uncertainty and improves the management of coastal aquifers. GeoFUSE's use of a surrogate model reduces computational costs, enabling rapid predictions for uncertainty quantification and decision making. This computational efficiency is particularly critical for scenarios requiring extensive Monte Carlo sampling or real-time response to dynamic events such as storm surges, droughts, or changes in groundwater pumping. By assimilating monitoring data, the framework improves salinity forecasts by reducing uncertainty in the geological models and providing decision-makers with a clearer understanding of potential risks. 

Additionally, GeoFUSE empowers stakeholders to prioritize mitigation strategies, such as adjusting pumping rates, implementing managed aquifer recharge, or investing in infrastructure to safeguard against seawater intrusion. Its ability to identify high-risk areas under various sea-level rise or recharge scenarios ensures that resources are allocated efficiently and effectively. By reducing reliance on computational resources, GeoFUSE is accessible for applications in resource-constrained environments, supporting broader efforts to manage groundwater sustainably in the face of climate change and increasing water demand. The model's performance, 

validated against PFLOTTRAN simulation results and prior statistics, confirms its predictive accuracy and robustness in model calibration. GeoFUSE's integration of monitoring data, computational efficiency, and predictive accuracy positions it as a transformative tool for managing complex challenges in coastal aquifers and beyond. 

# 5.4. Future Work, Model Scalability, and Caveats

GeoFUSE has demonstrated substantial potential in subsurface flow modeling and uncertainty quantification, but there is room for further improvement and scalability. One area of focus is enhancing the U-FNO model. Further adjustments could enhance its ability to account for fine-scale geological variations, which are crucial in heterogeneous environments, as well as climate factors to better address uncertain climate change scenarios. Strategies such as generating high-fidelity numerical simulations for training, leveraging multi-scale feature extraction techniques, developing advanced parameterization methods for geological models, and employing transfer learning to improve the training process will enable more efficient training and predictions within the GeoFUSE framework. 

Incorporating more complex factors—such as boundary conditions influenced by uncertain sea-level rise scenarios, varying recharge rates due to changing precipitation patterns, and extreme events like storm surges—could extend the surrogate model's capabilities and enhance its robustness to predict the impact of climate-induced variability. Addressing these complexities would enable GeoFUSE to more accurately simulate the intricate interactions between geological formations and hydrological processes across diverse and evolving environments. 

Future research could focus on extending GeoFUSE to three-dimensional (3D) models, which are critical for accurately simulating subsurface flow in coastal regions increasingly affected by seawater intrusion. However, extending GeoFUSE to 3D models presents several challenges, including the complexity of developing and simulating 3D models to generate sufficient training data, as well as the difficulty of integrating and matching sparse measurements from multiple data sources. A 3D framework would enable better integration of geological, geophysical, and geochemical data, offering a more comprehensive approach to evaluating both anthropogenic and natural influences on subsurface flow. 

The extended framework for 3D models will also require validation on real-world, large-scale systems beyond synthetic examples. This includes applying the framework to well-characterized field sites with extensive observational data, such as multiple Department of Defense sites. Validation efforts will involve quantitative comparisons of GeoFUSE's predictions against observed data and high-fidelity simulations to ensure accuracy and scalability. By addressing these challenges and improving scalability, GeoFUSE could evolve into a versatile tool for groundwater management across diverse environments, particularly in coastal regions facing critical issues such as groundwater depletion and climate change. 

# 6. Concluding Remarks

In this work, we developed a novel framework, GeoFUSE, to address the computational challenges associated with seawater intrusion modeling in coastal aquifers. GeoFUSE integrates the U-FNO surrogate model for fast spatio-temporal predictions with ESDMA for data assimilation and model calibration. The framework was applied to a 2D cross-section of a tidal stream-floodplain system, predicting pressure and salinity responses while accounting for geological heterogeneity and uncertainty in flow responses. The GeoFUSE approach enables efficient data assimilation, with PCA parameterizing Gaussian geological models and ESDMA calibrating heterogeneous models for posterior sampling. 

We trained the U-FNO model using 1,500 realizations and demonstrated its ability to significantly reduce computational costs compared to PFLOTTRAN simulations while maintaining predictive accuracy. The data assimilation framework was used to calibrate the geological models based on five years of observation data from three wells and predict salinity distribution and accumulation over a 20-year period. Results showed substantial uncertainty reduction for both models and flow responses, highlighting the effectiveness and efficiency of GeoFUSE. 

Future work will focus on extending GeoFUSE to large 3D models and incorporating more complex boundary conditions, including the impacts of climate change, sea-level rise, and extreme weather events. Expanding the 

framework to include pumping and injection strategies for seawater intrusion mitigation, as well as uncertainty quantification for optimization, will further enhance real-time predictions and decision-making processes. 

# Data Availability Statement

The data can be generated by solving the equations using the input parameters presented in the figures and methodology with PFLOTTRAN. The simulation input files and source code are available in Jiang et al. (2025). 

# Acknowledgments

This work was supported by the Automated Scenario Assessment of Groundwater Table and Salinity Response to Sea-Level Rise Project at Lawrence Berkeley National Laboratory, funded by the U.S. Department of Defense, Strategic Environmental Research and Development Program. 

# References



Bhattacharjya, R. K., & Datta, B. (2009). ANN-GA-based model for multiple objective management of coastal aquifers. Journal of Water Resources Planning and Management, 135(5), 314-322. https://doi.org/10.1061/(asce)0733-9496(2009)135:5(314) 





Cao, C., Zhang, J., Gan, W., Nan, T., & Lu, C. (2024). A deep learning-based data assimilation approach to characterizing coastal aquifers amid non-linearity and non-Gaussianity challenges. Water Resources Research, 60(7), e2023WR036899. https://doi.org/10.1029/2023wr036899 





Dodangeh, A., Rajabi, M. M., Carrera, J., & Fahs, M. (2022). Joint identification of contaminant source characteristics and hydraulic conductivity in a tide-influenced coastal aquifer. Journal of Contaminant Hydrology, 247, 103980. https://doi.org/10.1016/j.jconhyd.2022.103980 





Emerick, A. A., & Reynolds, A. C. (2013). Ensemble smoother with multiple data assimilation. Computers and Geosciences, 55, 3-15. https://doi.org/10.1016/j.cageo.2012.03.011 





Feng, L., Mo, S., Sun, A. Y., Wang, D., Yang, Z., Chen, Y., et al. (2024). Deep learning-based geological parameterization for history matching $\mathrm{CO}_{2}$ plume migration in complex aquifers. Advances in Water Resources, 193, 104833. https://doi.org/10.1016/j.advwatres.2024.104833 





Goebel, M., Pidisecky, A., & Knight, R. (2017). Resistivity imaging reveals complex pattern of saltwater intrusion along Monterey coast. Journal of Hydrology, 551, 746-755. https://doi.org/10.1016/j.jhydrol.2017.02.037 





Hammond, G. E., Lichtner, P. C., & Mills, R. (2014). Evaluating the performance of parallel subsurface simulators: An illustrative example with PFLOTTRAN. Water Resources Research, 50(1), 208-228. https://doi.org/10.1002/2012wr013483 





Han, Y., Hamon, F. P., Jiang, S., & Durlofsky, L. J. (2024). Surrogate model for geological $\mathrm{CO}_{2}$ storage and its use in hierarchical MCMC history matching. Advances in Water Resources, 187, 104678. https://doi.org/10.1016/j.advwatres.2024.104678 





Hussain, M. S., Javadi, A. A., Ahangar-Asr, A., & Farmani, R. (2015). A surrogate model for simulation-optimization of aquifer systems subjected to seawater intrusion. Journal of Hydrology, 523, 542-554. https://doi.org/10.1016/j.jhydrol.2015.01.079 





Jiang, S., & Durlofsky, L. J. (2023). Use of multifidelity training data and transfer learning for efficient construction of subsurface flow surrogate models. Journal of Computational Physics, 474, 111800. https://doi.org/10.1016/j.jcp.2022.111800 





Jiang, S., & Durlofsky, L. J. (2024). History matching for geological carbon storage using data-space inversion with spatio-temporal data parameterization. International Journal of Greenhouse Gas Control, 134, 104124. https://doi.org/10.1016/j.ijggc.2024.104124 





Jiang, S., Liu, C., & Dwivedi, D. (2025). GeoFUSE: An efficient surrogate model for seawater intrusion prediction and uncertainty reduction [Dataset]. GeoFUSE: An efficient surrogate model for seawater intrusion prediction and uncertainty reduction. https://doi.org/10.5281/ zenodo.15098752 





Ketabchi, H., Mahmoodzadeh, D., Ataie-Ashtiani, B., & Simmons, C. T. (2016). Sea-level rise impacts on seawater intrusion in coastal aquifers: Review and integration. Journal of Hydrology, 535, 235-255. https://doi.org/10.1016/j.jhydrol.2016.01.083 





Kingma, D. P., & Ba, J. (2014). Adam: A method for stochastic optimization. arXiv preprint arXiv:1412.6980. 





Laloy, E., Hérault, R., Jacques, D., & Linde, N. (2018). Training-image based geostatistical inversion using a spatial generative adversarial neural network. Water Resources Research, 54(1), 381-406. https://doi.org/10.1002/2017wr022148 





Laloy, E., Hérault, R., Lee, J., Jacques, D., & Linde, N. (2017). Inversion using a new low-dimensional representation of complex binary geological media based on a deep neural network. Advances in Water Resources, 110, 387-405. https://doi.org/10.1016/j.advwatres.2017.09.029 





Langevin, C. D., & Guo, W. (2006). MODFLOW/MT3DMS-based simulation of variable-density ground water flow and transport. Groundwater Series, 44(3), 339-351. https://doi.org/10.1111/j.1745-6584.2005.00156.x 





Langevin, C. D., Thorne, D. T., Jr., Dausman, A. M., Sukop, M. C., & Guo, W. (2008). SEAWAT version 4: A computer program for simulation of multi-species solute and heat transport. Tech. Rep. Geological Survey (US). 





Li, Z., Kovachki, N., Azizzadenesheli, K., Liu, B., Bhattacharya, K., Stuart, A., & Anandkumar, A. (2020). Fourier neural operator for parametric partial differential equations. arXiv preprint arXiv:2010.08895. 





Liu, Y., Sun, W., & Durlofsky, L. J. (2019). A deep-learning-based geological parameterization for history matching complex models. Mathematical Geosciences, 51(6), 725-766. https://doi.org/10.1007/s11004-019-09794-9 





Meray, A., Wang, L., Kurihana, T., Mastilovic, I., Praveen, S., Xu, Z., et al. (2024). Physics-informed surrogate modeling for supporting climate resilience at groundwater contamination sites. Computers & Geosciences, 183, 105508. https://doi.org/10.1016/j.cageo.2023.105508 





Mo, S., Zabaras, N., Shi, X., & Wu, J. (2019). Deep autoregressive neural networks for high-dimensional inverse problems in groundwater contaminant source identification. Water Resources Research, 55(5), 3856-3881. https://doi.org/10.1029/2018wr024638 





Nan, T., Zhang, J., Xie, Y., Cao, C., Wu, J., & Lu, C. (2024). Effective characterization of fractured media with PEDL: A deep learning-based data assimilation approach. Water Resources Research, 60(7), e2023WR036673. https://doi.org/10.1029/2023wr036673 





Provost, A. M., & Voss, C. I. (2019). SUTRA, a model for saturated-unsaturated, variable-density groundwater flow with solute or energy transport—Documentation of generalized boundary conditions, a modified implementation of specified pressures and concentrations or temperatures, and the lake capability. Tech. Rep. Geological Survey (US). 





Rajabi, M. M., & Ketabchi, H. (2017). Uncertainty-based simulation-optimization using Gaussian process emulation: Application to coastal groundwater management. Journal of Hydrology, 555, 518-534. https://doi.org/10.1016/j.jhydrol.2017.10.041 





Remy, N., Boucher, A., & Wu, J. (2009). Applied geostatistics with SGeMS: A user's guide. Cambridge University Press. 





Sreekanth, J., & Datta, B. (2010). Multi-objective management of saltwater intrusion in coastal aquifers using genetic programming and modular neural network based surrogate models. Journal of Hydrology, 393(3-4), 245-256. https://doi.org/10.1016/j.jhydrol.2010.08.023 





Tang, M., Liu, Y., & Durlofsky, L. J. (2020). A deep-learning-based surrogate model for data assimilation in dynamic subsurface flow problems. Journal of Computational Physics, 413, 109456. https://doi.org/10.1016/j.jcp.2020.109456 





Vo, H. X., & Durlofsky, L. J. (2014). A new differentiable parameterization based on principal component analysis for the low-dimensional representation of complex geological models. Mathematical Geosciences, 46(7), 775-813. https://doi.org/10.1007/s11004-014-9541-2 





Wen, G., Li, Z., Azizzadenesheli, K., Anandkumar, A., & Benson, S. M. (2022). U-FNO—An enhanced Fourier neural operator-based deep-learning model for multiphase flow. Advances in Water Resources, 163, 104180. https://doi.org/10.1016/j.advwatres.2022.104180 





Werner, A. D., Bakker, M., Post, V. E., Vandenbohede, A., Lu, C., Ataie-Ashtiani, B., et al. (2013). Seawater intrusion processes, investigation and management: Recent advances and future challenges. Advances in Water Resources, 51, 3-26. https://doi.org/10.1016/j.advwatres.2012.03.004 





Yabusaki, S. B., Myers-Pigg, A. N., Ward, N. D., Waichler, S. R., Sengupta, A., Hou, Z., et al. (2020). Floodplain inundation and salinization from a recently restored first-order tidal stream. Water Resources Research, 56(7), e2019WR026850. https://doi.org/10.1029/2019wr026850 





Yoon, S., Williams, J. R., Juanes, R., & Kang, P. K. (2017). Maximizing the value of pressure data in saline aquifer characterization. Advances in Water Resources, 109, 14-28. https://doi.org/10.1016/j.advwatres.2017.08.019 





Zhou, Z., & Tartakovsky, D. M. (2021). Markov chain Monte Carlo with neural network surrogates: Application to contaminant source identification. Stochastic Environmental Research and Risk Assessment, 35(3), 639-651. https://doi.org/10.1007/s00477-020-01888-9 





Zhou, Z., Zabaras, N., & Tartakovsky, D. M. (2022). Deep learning for simultaneous inference of hydraulic and transport properties. Water Resources Research, 58(10), e2021WR031438. https://doi.org/10.1029/2021wr031438 

