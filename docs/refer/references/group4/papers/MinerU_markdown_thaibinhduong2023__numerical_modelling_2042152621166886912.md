# Integrating numerical modelling and scenario‑based sensitivity analysis for saltwater intrusion management: case study of a complex heterogeneous island aquifer system

Ashneel Sharan $\bullet$ Bithin Datta $\cdot$ Alvin Lal 

Received: 4 December 2022 / Accepted: 22 March 2023 / Published online: 11 April 2023 $^ ©$ The Author(s) 2023 

Abstract Population growth, industrialisation and increasing agricultural demands have signifcantly stressed groundwater resources in Pacifc Island countries (PICs). Climate change and sea-level rise also afect the groundwater resources in PICs. These anthropogenic and natural factors give rise to saltwater intrusion (SWI), a major growing environmental problem in the PICs. SWI is a highly non-linear process which makes it more complex to manage. However, with the help of numerical modelling, SWI can be monitored, managed and controlled. In the present study, we used an illustrative study area where the hydrogeological parameters and other boundary conditions used are similar to the PICs aquifer systems in Vanuatu. The scenarios include changing the barrier wells, injection wells, recharge, hydraulic head, hydraulic conductivity and grid size. The numerical simulation model of the study area was developed, and diferent scenarios were tested using SEAWAT modules. Apart from salt, we also modelled leachate and engine oil present in the investigated study area 

to see how it afects the freshwater wells over time. The scenario-based sensitivity analysis tests indicate that injection wells, recharge and hydraulic conductivities are highly sensitive, and with the proper modifcation, SWI can be managed or regulated. The sensitivity of grid size showed that the simulated results varied within the $1 0 \%$ range of diferent gird sizes. Moreover, it was also found that the rise in sea level or coastal heads by $0 . 3 { - } 1 \mathrm { ~ m ~ }$ does not signifcantly cause further SWI encroachment in aquifers. The results from this study are very crucial in this modern era when freshwater needs in coastal areas, especially PICs, are rapidly increasing, and fresh groundwater resources are declining. The novel outcome presented in this study opens pathways for further detailed modelling and numerical studies in the feld of SWI management strategy development and is, therefore, benefcial for policymakers, groundwater modellers and general scientifc communities. 

Keywords SEAWAT $\cdot$ Heterogeneous $\cdot$ Complex aquifer $\cdot$ Pacific island countries $\cdot$ Sensitivity analysis $\cdot$ Saltwater intrusion 

# Introduction

Groundwater is the oldest and most widely used water resource on Earth, whereby $3 5 \%$ of water is used by humans supplied through sub-surface aquifers worldwide (Frankel, 2015). Groundwater usage 

has increased in the last few decades merely due to agricultural demands, population growth and industrialisation (Hamed et al., 2018; Howard, 2015). The increase in demand for groundwater resources has imposed a lot of stress and environmental problems in coastal aquifers across the globe. Saltwater intrusion (SWI) is one of the major environmental problems faced by coastal aquifers due to the over-abstraction of groundwater (Alley et  al., 1999; Michael et  al., 2017; Sharan et al., 2021). SWI occurs when the density of the groundwater is less than that of seawater when they hydraulically interact, forming depression and ascension zones. SWI is also described as the degradation or contamination of groundwater when the salinity of freshwater aquifers increases. Freshwater is identifed by determining the total dissolved solids (TDS) present in the water. Freshwater has $\mathrm { T D S } < 1 0 0 0 ~ \mathrm { m g / L }$ , whereas salty water has $\mathrm { T D S } > 3 5 , 0 0 0 ~ \mathrm { m g / L }$ . Table 1 shows the general salinity classifcations of diferent water types. 

Pacifc Island countries (PICs) use groundwater daily for drinking, cooking, washing, farming, irrigation, etc. Climate change, natural disasters, overabstraction and other anthropogenic factors constantly afect the groundwater resources in PICs (Sharan et al., 2021). The groundwater resources in PICs are also prone to SWI problems. Hence, there is a need for groundwater modelling tools to tackle the SWI in the coastal aquifers in PICs. Table 2 summarises the twelve PICs profle, their water resources and the signifcant contaminants afecting their water resources. The summary vividly indicates that SWI is a major issue in small island nations afecting their coastal aquifers. The studies conducted in managing the SWI problems are very limited in all the PICs except for 

Kiribati, where the research is active with some published reports and papers. 

Coastal aquifers need to be monitored frequently, and it is essential to know the exact landward extent of saline water and freshwater discharge to maintain the saltwater-freshwater interface at equilibrium. There are numerous techniques and tools for preventing, managing and minimising the SWIs. The detailed techniques and tools are thoroughly described by Sharan et al. (2021). Three-dimensional (3D) numerical modelling techniques are one of the reliable, efcient and cost-efective tools for preventing, managing and minimising the SWIs in coastal aquifers (Lal & Datta, 2017; Roy & Datta, 2020; Sharan et al., 2021, 2023). PICs have used a limited number of numerical models to manage the SWI. Some of the 3D numerical models used in PICs groundwater management include SEAWAT (Bosserelle et  al., 2015), SUTRA (Kumar, 2016) and FEMWATER (Lal & Datta, 2018, 2019). A SEAWAT-based numerical model has only been developed for the Bonriki aquifer $\left( 1 . 3 8 5 ^ { \circ } \mathrm { ~ N ~ } _ { \right. }$ , $1 7 3 . 1 4 4 ^ { \circ } \mathrm { ~ E ~ }$ in Kiribati to manage SWIs. However, more work still needs to be done, and the complexity of the conceptual model needs to be considered for the Bonriki aquifer. The SWI is a non-linear process. Hence, developing a complex model and using all possible boundary conditions will give optimum SWI management strategies. 

SEAWAT-based numerical simulation models are developed using fnite diference techniques. SEA-WAT code is used for complex geometrics, and geological settings, including SWI, submarine groundwater discharge, brine transport and groundwater fow near salt domes (Cobaner et  al., 2012). Guo et  al. (2019) studied the efects of sea-level fuctuations, 


Table 1 General salinity classifcation (Hillel, 2000)


<table><tr><td>Water type</td><td>Total dissolved solids (mg/L)</td><td>Electrical conductivity (μS/cm)</td><td>General usage</td></tr><tr><td>Rainfall</td><td>≤20</td><td>≤30</td><td>Drinking and all irrigation, also suitable for all livestock</td></tr><tr><td>Wastewater effluents</td><td>250–800</td><td>373–1194</td><td>Drinking and all irrigation, also suitable for all livestock</td></tr><tr><td>Freshwater</td><td>&lt;1000</td><td>&lt;1500</td><td>Drinking and all irrigation, also suitable for all livestock</td></tr><tr><td>Brackish water</td><td>1000–10,000</td><td>1501–15,000</td><td>Not suitable for drinking, but used for aquaculture, cooling water for power generation
Saline water (TDS=2000–10,000 mg/L)</td></tr><tr><td>Seawater</td><td>&gt;35,000</td><td>&gt;52,000</td><td>Not suitable for drinking or irrigation, also known as brine water, can be used for limited mining or industrial purposes</td></tr></table>


Table 2 Pacifc Island countries profle and water resources


<table><tr><td>\(Country^a\)</td><td>Approximate population (in 2020)\(^a\)</td><td>Land area (\(km sq.\))\(^a\)</td><td>\(Island geology^b\)</td><td>Major source of income\(^c\)</td><td>Major water sources\(^c\)</td><td>Major water contami-nants or \(problems^c\)</td><td>Saltwater intrusion studies\(^c\)</td></tr><tr><td>Cook Islands</td><td>17,595</td><td>236</td><td>Atoll, volcanic, vol- canic and limestone</td><td>Tourism, agriculture, pearls</td><td>Desalination, ground- water, rain and surface water</td><td>Septic tank leakage, animal and human waste SWI</td><td>Very limited</td></tr><tr><td>Fiji</td><td>909,466</td><td>18,272</td><td>Volcanic, limestone, atoll</td><td>Tourism, sugarcane, agriculture</td><td>Groundwater and surface water</td><td>Over-abstraction of groundwater, waste disposals, SWI</td><td>Very limited</td></tr><tr><td>Kiribati</td><td>123,419</td><td>811</td><td>Majority atoll, 1 limestone</td><td>Foreign aid, seafood exports, copra</td><td>Desalination, ground- water, rainwater</td><td>SWI, animal waste, droughts, over-abstraction., SWI</td><td>Active</td></tr><tr><td>Nauru</td><td>10,903</td><td>21</td><td>Limestone</td><td>Foreign aid, seafood export, tourism, agri- culture</td><td>Desalination, ground- water, rainwater</td><td>Sewage, long droughts, over-abstraction, SWI</td><td>Very limited</td></tr><tr><td>Niue</td><td>1648</td><td>260</td><td>Limestone</td><td>Agriculture</td><td>Groundwater</td><td>Animal and human waste, over-abstrac-tion</td><td>Very limited</td></tr><tr><td>Palau</td><td>18,233</td><td>459</td><td>Limestone, volcanic</td><td>Agriculture and Seafood</td><td>Groundwater, rain and surface water</td><td>Deforestation, sediment erosion, pesticides, human and animal waste</td><td>Very limited</td></tr><tr><td>Papua New Guinea (PNG)</td><td>9,292,169</td><td>46,2840</td><td>Atolls, coral Is., vol- canic, limestone</td><td>Agriculture, mining, crude oil</td><td>Groundwater, rain and surface water</td><td>Farm chemicals, fertilizers, over-abstraction, SWI</td><td>Very limited</td></tr><tr><td>Samoa</td><td>202,239</td><td>2842</td><td>Volcanic</td><td>Agriculture, seafood export, tourism, copra</td><td>Groundwater and surface water</td><td>sediment erosion, human and animal waste, SWI</td><td>Very limited</td></tr><tr><td>Solomon Islands</td><td>721,159</td><td>28,896</td><td>Atolls, volcanic, limestone</td><td>Log exports</td><td>Groundwater, rain- water</td><td>Animal and human waste, over-abstrac-tion, SWI, logging</td><td>Very limited</td></tr><tr><td>Tonga</td><td>107,749</td><td>747</td><td>Volcanic, limestone, limestone and sand, mixed</td><td>Agriculture, tourism</td><td>Groundwater</td><td>Farm chemicals, ani- mal waste, fertiliz- ers, over-abstraction, SWI</td><td>Very limited</td></tr></table>


Table
2 (continued)


<table><tr><td>Countrya</td><td>Approximate population (in 2020)a</td><td>Land area (km sq.)a</td><td>Island geologyb</td><td>Major source of incomec</td><td>Major water sourcesc</td><td>Major water contami-nants or problemse</td><td>Saltwater intrusion studiesc</td></tr><tr><td>Tuvalu</td><td>12,066</td><td>26</td><td>Atoll</td><td>Fishing licence to foreign vessels</td><td>Groundwater and rainwater</td><td>Highly contaminated groundwater, ani-mal, factory, human waste, chemicals, erosion, SWI</td><td>Very limited</td></tr><tr><td>Vanuatu</td><td>321,832</td><td>12,189</td><td>Majority volcanic, sand and limestone</td><td>Agriculture, seafood export, tourism</td><td>Groundwater and rainwater</td><td>SWI, animal, fac-tory, human waste, chemicals</td><td>Very limited</td></tr></table>


Source: aWorld Population Review (2022) 



bFalkland (2002) 



cSharan et al. (2021) 


groundwater pumping, and inland recharge on SWI in complex coastal aquifers. The authors developed the numerical model using SEAWAT and calibrated the hydrogeological parameters using real-time data. The authors found that their simulated groundwater level and salt concentrations were comparable with the results from the observation wells. Moreover, they also reported that high and low tide portrays a major role in SWI in coastal aquifers. 

Hagagg (2019) used the SEAWAT code to examine the level of SWI in the Karstic aquifer of El Negila $( 3 0 . 7 5 ^ { \circ } \mathrm { ~ N ~ }$ , $3 0 . 6 9 8 ^ { \circ } \mathrm { ~ E ~ }$ ). The author tested the scenarios, including increased sea-level heights and pumping activities for 2022. The author reported that the SWI would increase if the pumping rates and sea level heights increased. Hamidi et  al. (2021) used the SEAWAT code to model the SWI for the Rmel-Oulad Ogbane coastal aquifer in Larache, Morocco. The authors focused on two scenarios which include climate change and sea-level rise (SLR). The authors reported that the over-pumping of groundwater and SRL caused by climate change are the primary driv - ers of SWI in coastal aquifers. Moreover, the authors also reported that climate change also reduces the natural recharge, which eventually reduces the fresh groundwater resources. 

The SLR, climate change and over-abstraction of groundwater afect the quantity and quality of groundwater resources in PICs. These factors also cause SWI in coastal aquifers. Hence, managing the anthropogenic and natural factors afecting groundwater resources is very important. A numerical modelling approach is considered for this study to establish proper links between climate change, SLR and over-abstraction. This study will test diferent scenarios, and sensitivity analysis will be conducted by changing various parameters in our model domain. Moreover, multi-species contaminants will be introduced and modelled within our model domain. To the best of our knowledge, some combinations of diferent scenarios tested in this study have never been investigated in previous studies. Moreover, the combined SWI and other species fow and transport will be the frst for PICs. This study will be benefcial to hydrogeologists and groundwater professionals in considering various scenarios while developing their models using SEAWAT. Moreover, this study will provide better scenarios capable of managing SWIs. Also, this study will show how multi-species 

contaminants are transported in coastal aquifers using SEAWAT, which will beneft lawmakers in drawing up policies for controlling these contaminant species before it contaminates the freshwater wells. 

# Methods

Saltwater intrusion is a complex non-linear process that requires mathematical models like numerical models to build the case simulation and provide management strategies for controlling saltwater intrusion. The numerical simulation model was developed using SEAWAT modules in groundwater modelling system (GMS). SEAWAT numerical code was developed to simulate 3D, variable density, transient groundwater fow in porous medium combining MODFLOW and MT3DMS programs. MODFLOW solves the nonlinear variable density fow equations, and MT3DMS solves the non-linear temporal and spatial salt or solute transport equations (Guo & Langevin, 2002). 

# Governing equations

The variable-density fow process solves the following form of the variable-density groundwater fow equation (tensors and vectors are shone in bold) (Langevin et al., 2008): 

$$
\begin{array}{l} \nabla \cdot \left[ \rho \frac {\mu_ {0}}{\mu} K _ {0} \left(\nabla h _ {0} + \frac {\rho - \rho_ {0}}{\rho_ {0}} \nabla z\right) \right] \tag {1} \\ = \rho S _ {s, 0} \frac {\partial h _ {0}}{\partial t} + \theta \frac {\partial \rho}{\partial C} \frac {\partial C}{\partial t} - \rho_ {s} q _ {s} ^ {\prime} \\ \end{array}
$$

where $\rho _ { 0 }$ is the fuid density $( \mathrm { k g } / \mathrm { m } ^ { 3 } )$ at the reference concentration and reference temperature; $\mu$ is dynamic viscosity $( \mathrm { k g / m d } )$ ; $K _ { 0 }$ is the hydraulic conductivity tensor of material saturated with the reference fuid (m/day); $h _ { 0 }$ is the hydraulic head (m) measured in terms of the reference fuid of a specifed concentration and temperature (as the reference fuid is commonly freshwater); $S _ { s , 0 }$ is the specifc storage $\mathrm { { ( 1 / m ) } }$ , defned as the volume of water released from storage per unit volume per unit decline of $h _ { \theta }$ ; t is time (day); $\theta$ is porosity (dimensionless); $C$ is salt concentration $( \mathrm { k g } / \mathrm { m } ^ { 3 } )$ ; and $q _ { \textit { s } } ^ { \prime }$ is a source or sink (1/ day) of fuid with density $\rho _ { s } .$ 

The integrated MT3DMS Transport process solves the following form of the solute transport equation: 

$$
\begin{array}{l} \left(1 + \frac {\rho_ {b} K _ {d} ^ {k}}{\theta}\right) \frac {\partial (\theta C ^ {k})}{\partial t} = \nabla \bullet (\theta D \bullet \nabla C ^ {k}) - \nabla \bullet (q C ^ {k}) \\ - q _ {s} ^ {\prime} C _ {s} ^ {k} + \sum_ {k = 1} ^ {N} R _ {k} \tag {2} \\ \end{array}
$$

where $\rho _ { b }$ is the bulk density (mass of the solids divided by the total volume) $( \mathrm { m g } / \mathrm { m } ^ { 3 } )$ , $K _ { d } ^ { k }$ is the distribution coefcient of species k $( \mathrm { m } ^ { 3 } / \mathrm { k g } )$ , $C ^ { k }$ is the concentration of species k $\mathrm { ( k g / m ) }$ ), $\pmb { D }$ is the hydrodynamic dispersion coefcient tensor $( \mathrm { m } ^ { 2 } / \mathrm { d } )$ , $\pmb q$ is specifc discharge (m/day), and $C _ { s } ^ { k }$ is the source or sink concentration $( \mathrm { k g } / \mathrm { m } ^ { 3 } )$ of species $k$ . R $_ k ( k = 1 , \ldots N )$ is the chemical reaction term $( \mathrm { k g } / \mathrm { m } ^ { 3 } \mathrm { d a y } )$ of species $k$ . 

In previous versions of SEAWAT, $\frac { \mu _ { 0 } } { \mu }$ was approximated as one, and thus, viscosity efects were neglected, and fuid density was treated as a simple linear function of only one solute species. In SEAWAT version 4, fuid density and viscosity can be calculated using concentrations from one or more solute species. These equations of state relate the density and viscosity terms in Eq. 1 to one or more of the MT3DMS species concentrations $( C ^ { k } )$ in Eq. 2. By allowing one or more of the MT3DMS species to afect fuid density and viscosity, variable-density groundwater fow can be coupled with simultaneous solute and heat transport (Langevin et al., 2008). Moreover, the previous version of SEAWAT and variable density groundwater fow and transport equations are given in by Guo and Langevin (2002) and Zheng and Wang (1999). 

# Study area

An illustrative study area representing an island aquifer system was used to simulate the 3D saltwater intrusion process and test diferent SWI management scenarios. The one-layer unconfned aquifer used in this study was $1 2 5 . 5 8 ~ \mathrm { k m } ^ { 2 }$ . The aquifer system considered was complex, heterogeneous and isotropic in nature, with diferent values of hydraulic conductivities and porosities in the horizontal direction. The hydraulic conductivities for area portions 1, 2 and 3 are 10 m/day, 15 m/day and 20 m/day, respectively. Also, the porosities for area portions 1, 2 and 

3 are 0.2, 0.28 and 0.32, respectively. The study area consisted of an ocean boundary, three rivers, pumping wells, barrier wells, monitoring wells, industrial waste and oil dumping sites, as shown in Fig.  1. The dumping site is assumed to be leaking at a prolonged rate, whereby the leachate and oil are seeping into the groundwater system. The annual rainfall for the area was 115 in/year. The illustrative study area is an actual groundwater pumping site in Vanuatu ( $1 5 . 3 7 6 7 ^ { \circ } \mathrm { S }$ , $1 6 6 . 9 5 9 2 ^ { \circ } \mathrm { ~ E ~ }$ in Pacifc Island countries (PICs). PICs do not have enough groundwater data to calibrate and validate groundwater models. Due to the unavailability of the hydraulic heads, groundwater pumping and water concentrations data, we treated the area as an illustrative study area utilising the feld data to the extent available to resemble the PICs aquifer system. The dumping site and the number of wells and rivers created in the model domain are added to introduce more complexity to the model. However, some boundary conditions and hydrogeological parameters are realistic and taken from the actual study area in Vanuatu. 

# Model discretisation

The MODFLOW-2000 module was used to develop the conceptual model domain of the current study area. The length of the study area in the $X .$ -direction was $1 3 , 8 2 2 . 1 5 \mathrm { m }$ , the length in Y-direction was $9 0 8 3 . 8 0 \mathrm { m }$ and the length in Z-direction was $1 0 0 \mathrm { ~ m ~ }$ 1. The cell size used to create the fnite-diference grids was $5 0 \mathrm { m } \times 5 0 \mathrm { m }$ . The number of nodes was 1,010,748, and the number of cells was 50,414. The grid top elevation was $2 0 0 \mathrm { m }$ , and the grid bottom elevation was $1 0 0 \mathrm { m }$ . 

# Numerical model and boundary conditions

The study area was divided into three small area portions representing an island aquifer system. Area portion 1 had fne to medium-grained sand, area portion 2 had coarse-grained sand, and area portion 3 had sand/gravelly sand. The top boundary was a free surface, and the bottom boundary was treated as a nofow boundary. There were three no-fow boundaries within the model domain. One was between rivers 1 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/7df9c054-b273-4678-b578-e52b72975594/50ded98e609b16f0b1a1cac72a04d4f0f7b5ace6a804c2c9debf530f085cb648.jpg)



Fig. 1 Plan view of the study area


and 2, the other was towards the north-eastern side, and the third no-fow boundary was on the western side of the model domain. The boundary on the south side of the model domain was the coastal side boundary, and it was considered the specifed head (constant head boundary), with the heads being at $1 8 1 \mathrm { ~ m ~ }$ each for two diferent nodes. River 1 head value of the eastern boundary was $1 8 2 \mathrm { ~ m ~ }$ , and $1 9 0 \mathrm { ~ m ~ }$ of the northwestern boundary. River 2 head value of the eastern boundary was $1 8 8 ~ \mathrm { m }$ , and 195 m of the northwestern boundary. River 3 head value on the western side was $1 9 0 \mathrm { ~ m ~ }$ , whereas $1 9 5 \mathrm { ~ m ~ }$ was on the northeastern boundary. The thickness of the aquifer was $9 5 ~ \mathrm { m }$ . Twenty-two pumping wells and 10 monitoring location wells were uniformly placed along the model domain. The barrier wells and injection wells were also introduced in the model domain after testing different SWI management strategies. Pumping wells act as the sink to the system, whereas injection wells can be considered as sources to the system. The uniform 

pumping of $1 0 , 0 0 0 \ \mathrm { m } ^ { 3 } / \mathrm { d a y }$ from 22 pumping wells was considered. The pumping rates and locations of production wells were not changed because we wanted to compare the best scenarios for managing the saltwater intrusions. Also, changing the pumping rates could have increased our simulations, and our numerical modelling would have become computationally expensive. However, the rates of pumping have been altered by adding barrier wells and injection wells. Recharge was also used as a source to the model domain uniformly. The recharge rates and other hydrogeological parameters used in the development of the model are given in Table 3. 

The conceptual model was developed and simulated in a steady-state using MODFLOW. The simulated heads were then used as initial heads for the transient simulation in MT3DMS and SEAWAT. The maximum stress period used was 10,950  days. We simulated the hydraulic head values in a steady state, until the diference in heads was not large. Then, we 


Table 3 Model parameters and their values used in the numerical simulations


<table><tr><td>Definition</td><td>Values</td><td>S.I. Units</td></tr><tr><td rowspan="2">Area portion 1 (fine to medium-grained sand)</td><td>Hydraulic conductivity, K=10</td><td>K=m/day</td></tr><tr><td>Porosity=0.2</td><td>Porosity=dimensionless</td></tr><tr><td rowspan="2">Area portion 2 (coarse-grained sand)</td><td>Hydraulic conductivity, K=15</td><td></td></tr><tr><td>Porosity=0.28</td><td></td></tr><tr><td>Area portion 3</td><td>Hydraulic conductivity, K=20</td><td></td></tr><tr><td>(sand/gravelly sand)</td><td>Porosity=0.32</td><td></td></tr><tr><td>Horizontal anisotropy</td><td>1</td><td>Dimensionless</td></tr><tr><td>Freshwater density</td><td>1000</td><td>kg/m3</td></tr><tr><td>Seawater density</td><td>1025</td><td>kg/m3</td></tr><tr><td>Saltwater concentration</td><td>35</td><td>kg/m3</td></tr><tr><td>Specific storage</td><td>0.0035</td><td>1/m</td></tr><tr><td>River conductance</td><td>1</td><td>m2/dm</td></tr><tr><td>Longitudinal dispersivity</td><td>20</td><td>m</td></tr><tr><td>Recharge</td><td>0.0004</td><td>m/day</td></tr><tr><td>Stress period</td><td>30</td><td>years</td></tr><tr><td>Density/con. constant, F</td><td>0.7143</td><td>dimensionless</td></tr><tr><td>Leachate recharge concentration</td><td>30,000</td><td>kg/m3</td></tr><tr><td>Bulk density</td><td>60,000</td><td>kg/m3</td></tr><tr><td>Oil recharge concentration</td><td>20,000</td><td>kg/m3</td></tr><tr><td>Leachate dissolved rate</td><td>0.00005</td><td>1/day</td></tr><tr><td>Leachate sorbed rate</td><td>0.00005</td><td>1/day</td></tr><tr><td>Leachate sorption const</td><td>0.000006</td><td>m3/kg</td></tr><tr><td>Oil sorption const</td><td>0.000003</td><td>m3/kg</td></tr><tr><td>Oil dissolved rate</td><td>0.00008</td><td>1/day</td></tr><tr><td>Oil sorbed Rate</td><td>0.00008</td><td>1/day</td></tr></table>

used these as initial heads in transient simulations. The initial salt concentrations were assumed to be zero as we did not have any salinity data from Vanuatu. If we had some data, then we could have used that to simulate our initial concentrations. The advection, dispersion, source and sink mixing packages and chemical reaction packages were used for solute transport. The species that are simulated are defned as salt in the MODFLOW and MT3DMS modules. Once the fow and solute modules were ready, we initiated SEAWAT-version 4 modules using the variable-density fow (VDF) package. To calculate the internodal density within the model domain, we used an upstream-weighted algorithm within the SEAWAT module. The freshwater density was used as the reference fuid density in the SEAWAT module. The density and concentration slope constant factor $F$ was also used to prevent the model to over-estimate the freshwater lens. If we treat $F { = } 0$ , then as the concentration changes, there will be no change in the density. Hence, the results will be similar to the results simulated by MT3DMS. Hence, SEAWAT was used to generate the results because it uses VDF (freshwater and seawater) to make the freshwater lens difcult to circulate freely, forming a zone of transition. 

# Different scenarios tested

The numerical simulation model was developed using the SEAWAT module, and the diferent scenarios were tested to fnd the best SWI management strategies in coastal aquifers. Seven diferent scenarios were tested, and the sensitivity analysis was done to see how the model would behave if diferent parameters were changed. The diferent scenarios include the changes in barrier wells, injection wells, hydraulic conductivities and porosities, recharge rates, hydraulic heads, multi-species and grid size. The fnitediference method was to discretise the grids. The fnite-diference grid method allows us to change different parameters without changing the grid size and node locations. However, if we use the fnite-element method, it is challenging to test diferent scenarios using diferent parameters because every time, the mesh will change, eventually changing the mesh size and node locations. Hence, conducting the sensitivity analysis becomes more challenging. 

# Results

# Scenario 1: Increasing the number of barrier wells

The current study area had 5 barrier wells (BWs) placed uniformly near the ocean boundary. In this scenario, the number of BWs was increased by $5 0 \%$ . The 5 additional BWs were also placed uniformly in the model domain along the ocean boundary and marked as BW′, as shown in Fig.  1. The study area was initially modelled without using any BWs. It was also modelled using 5 BWs and then increasing the number of BWs by $5 0 \%$ . The results did not show signifcant variations in the salt concentrations in either of the situations. Hence, we simulated our model using 5 BWs and tested how the salt concentration at various MLs would change if we increased the BWs at uniform locations. The model domain was mapped with 10 BWs, and all the other boundary conditions and hydrogeological parameters remained the same. The BWs acted as the sink to the system, and the pumping rate of the 5 BWs was considered as $1 2 , 0 0 0 \mathrm { m } ^ { 3 } / \mathrm { d a y }$ . 

SEAWAT simulation was carried out, and the result was recorded at various time steps. The plan view of the 3-time steps (10, 20, 30  years) with the $5 0 \%$ increased BWs is shown in Fig. 2(b-10 to b-30). Figure  2 (a-10 to a-30) show the base case results or the controlled simulated results. (Figure  3)The movement of saline water towards the PWs is clearly shown in the diferent time steps. The side view at ML1 was also recorded, and the results are shown in Fig.  4(a-10–a-30). The graph clearly shows how the SWI occurs at ML1 in 30 years. The variations in the salt concentration in the model domain are shown in the plan view and the side view, Figs. 2(b-10 to b-30) and 4(b-10 to b-30), respectively. The fgures with the numbers after the letter indicate the year to which the simulated result corresponds. The side view of this scenario was taken at ML 1. Hence, Figs.  5a and 4(b-10 to b-30) show how the concentration was decreased at ML 1. However, seaward of ML 1, the concentration was $\approx 3 9 . 5 \mathrm { k g } / \mathrm { m } ^ { 3 }$ , shown in red. 

Moreover, 10 monitoring location wells (ML) were uniformly placed in the model domain to record the salt concentration values. The salt concentration after 10  years, 20  years and 30  years was plotted against the salt concentrations of these MLs without BW′ and any changes in the boundary conditions or 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/7df9c054-b273-4678-b578-e52b72975594/3bfc8c724a052f3a3f1ce57646f2f1cb7d16fa4edcacf357187990b401433d2c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/7df9c054-b273-4678-b578-e52b72975594/5201c637eec06eaf7e3eaa77ecbc4057aedbd02dfc2202fe26ae09a369de0bef.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/7df9c054-b273-4678-b578-e52b72975594/c98945a8f7237325f91c9f105b963555ab350263c29453f53e11c3db559a1a0a.jpg)



Fig. 2 (a-10–a-30), (b-10–b-30) and (c-10–c-30) show the plan view of the simulated results of saltwater intrusion for the controlled area, the addition of barrier wells (scenario 1) and



increasing the hydraulic conductivities and porosities (scenario 2), respectively. The -10, -20 and -30 represent the time steps 10, 20 and 30 years, respectively


hydrogeological parameters. To compare the changes in the salt concentrations at various MLs, a bar graph was plotted using the concentrations at 10 MLs with the new simulated values and the initial simulated values referred to as controlled values for this research. The comparison of diferent salt concentrations at diferent MLs is shown in Fig. 5a. MLs 1–5 and 10 showed the changes in the concentrations, whereas MLs 6–9 did not show signifcant changes bearing the concentration values close to $0 \mathrm { k g } / \mathrm { m } ^ { 3 }$ . 

The salt concentrations for ML 1 at 10–20-30- year time step were decreased by $3 1 . 5 7 \%$ , $2 . 8 5 \%$ and $1 . 7 6 \%$ , respectively. For ML 2, the salt concentration at the 10-year time step was $0 . 0 5 4 \mathrm { k g } / \mathrm { m } ^ { 3 }$ , whereas the salt concentration for the initial set-up was $0 . 0 0 0 5 3 \mathrm { k g } /$ $\mathrm { m } ^ { 3 }$ . The 20-year time step and 30-year time step show $7 8 . 0 5 \%$ and $4 . 0 3 \%$ increase in salinity, respectively. For ML 3, no signifcant changes were noted for the 10-year time step, whereas 20-year and 30-year time steps show a $7 . 1 1 \%$ and $0 . 7 7 \%$ increase in salinity. For ML 4, $7 2 . 5 8 \%$ , $1 . 5 3 \%$ and $0 . 9 0 \%$ increments of salt concentration were noted for 10–20-30-year time 

steps, respectively. Similarly, for ML 5 and 10, the 10-year time step showed a signifcant increment of salt concentration, whereas the increase was relatively small for 20- and 30-year time steps. 

Scenario 2: Increasing the hydraulic conductivity, porosity and BWs 

The hydraulic conductivities and porosities in diferent area portions were increased by $5 0 \%$ from the initial values. The new hydraulic conductivities for area portions 1 to 3 were 20 m/day, 30 m/day and $4 0 ~ \mathrm { m } /$ day, respectively. The new porosity values for area portions 1 to 3 were 0.4, 0.54 and 0.64, respectively. Also, the extra BWs which were introduced in scenario 1 were also maintained in scenario 2. The plan view of the salt concentrations at diferent time steps for scenario 2 is shown in Fig. 2(c-10 to c-30). From the graph, we can see that the saltwater fow into the aquifer from 10 to 30 years is reduced. However, the salt concentrations near the coastline have increased to a value of $3 9 ~ \mathrm { k g } / \mathrm { m } ^ { 3 }$ . In addition, the saltwater did 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/7df9c054-b273-4678-b578-e52b72975594/5afbcd4dd1bf005daefa5a7c71ddc53304dfce305faaea3e3d1e46184d5ac6c5.jpg)



Fig. 3 (a-10–a-30), (b-10–b-30) and (c-10–c-30) show the plan view of the simulated results of saltwater intrusion for changing recharge (scenario 3), the addition of injection wells


not reach PWs 1, 2, 8 and 10. Whereas, in the scenarios without changing the hydraulic conductivity and porosity, it shows the saltwater encroachments of the PWs close to the coastline. 

The side view of scenario 2 was viewed from ML 1, and the results are shown in Fig. 4(c-10 to c-30). From the graph, it can be seen that as the hydraulic conductivity and porosity increase, the saltwater concentration decreases. Also, the salt concentration towards the southwest of ML 1 has increased, as shown in dark red colours. These salt concentrations and SWI can be compared with the side view of scenario 1. 

Moreover, the salt concentrations at 10 MLs were recorded after the SEAWAT simulation with increased hydraulic conductivities, porosities and BWs′. Only three-time step data was recorded to minimise the computational burden. A bar graph was plotted to compare the changes in the salt concentrations at various MLs with the controlled simulated results. The comparison of diferent salt concentrations at diferent MLs is shown in Fig. 5b. MLs 1–5 and ML 10 showed the changes in the concentrations, whereas MLs 6–9 

(scenario 4) and increasing the hydraulic heads (scenario 5), respectively. The -10, -20 and -30 represent the time steps 10, 20 and 30 years, respectively 

did not show any signifcant changes bearing the concentration values close to $0 \mathrm { k g } / \mathrm { m } ^ { 3 }$ . The salt concentration decreased vastly at all MLs when the hydraulic conductivity and porosity increased. 

The salt concentration at ML1 for the controlled simulated result was $3 2 . 2 4 8 ~ \mathrm { k g } / \mathrm { m } ^ { 3 }$ , whereas the simulated concentration at ML 1 for this scenario was $0 . 0 3 8 8 \mathrm { k g } / \mathrm { m } ^ { 3 }$ for a 10-year time step. The diference in these two concentrations resulted in a $9 9 . 8 8 \%$ decrease in the salt concentration. Moreover, there was a $6 3 . 3 4 \%$ decrease at the 20-year time step and an $1 8 . 8 3 \%$ decrease at the 30-year time step for ML 1. Similarly, for ML 2, a $9 9 . 9 9 \%$ , $9 9 . 4 6 \%$ and $7 0 . 4 3 \%$ decrease in salt concentrations for 10-, 20-, and 30-year time steps was observed, respectively. For ML 3 and 4 at the 10- and 20-year time step, the concentrations decreased by more than $9 0 \%$ . However, the salt concentration for ML 3 at 30-year time steps decreased by $6 0 . 9 \%$ , and for ML 5, it decreased by $3 0 . 0 4 \%$ . A similar range of $\%$ decrease was noted for ML 5. For ML 10, at 10–20-30-year time steps, the salt concentration was decreased by $8 5 . 1 9 \%$ , $1 3 . 5 2 \%$ 

and $0 . 3 0 \%$ , respectively. Moreover, with increasing time, the diference in the salt concentrations at various MLs will be very less. To achieve this, we have to run our model for a longer time. However, in real life, there are a lot of uncertainties; hence, prediction becomes challenging. 

# Scenario 3: Increasing the recharge rate

The initial recharge value for the entire model domain was 0.0004 m/day. However, in this scenario, we have increased the recharge rate into the model domain by $5 0 \%$ . The new recharge value for this scenario was 0.0008 m/day. All the other parameters and boundary conditions remained the same. We have also reduced the BWs to 5 as this was the initial set-up for the controlled or illustrative study area. The plan view of the salt concentrations at 3 diferent time steps for this scenario is shown in Fig.  3(a-10 to a-30). The controlled results indicate that the salt concentrations for the coastal MLs (MLs 1–5, 10) are $\approx 3 5 ~ \mathrm { k g } / \mathrm { m } ^ { 3 }$ , as shown in Fig. 2(a-10 to a-30). The signifcant changes in the SWI show after 20 years as the saltwater concentrations are lower than $3 0 ~ \mathrm { k g } / \mathrm { m } ^ { 3 }$ for the coastal side MLs. 

The side view of the saltwater movement into the coastal aquifer for this scenario was viewed from ML 1, and the results are shown in Fig. 4(d-10 to d-30). The side view can be easily compared with other scenarios. However, we have used the controlled side view to interpret our results. From Fig.  4(d-10 to d-30), it can be seen that the salt concentrations at various grids around the ML 1 have decreased. The brackish water zone was also increased, as shown on the left side of Fig. 4(d-10). The salt concentrations at 10 MLs were recorded for 3-time steps and compared with the initial simulated concentrations. A bar graph was also plotted for this scenario, and the results are shown in Fig. 5c. 

The bar graph was only signifcant for MLs 1–5 and 10, whereas MLs 6–9 had salt concentration values very close to $0 ~ \mathrm { k g / m } ^ { 3 }$ . From the bar graph, it can be seen that for all time steps, the concentration decreases if we increase the recharge by $5 0 \%$ . The 10-year time step showed a considerable decrease in salt concentrations, with MLs 4 and 5 showing $8 1 . 9 8 \%$ and $7 8 . 7 9 \%$ , respectively. The 20-year and 30-year time steps for MLs 4–5 portrayed a $1 6 . 4 \%$ and $9 . 3 \%$ decrease, respectively. Similarly, other MLs 

showed a considerable percentage decrease in salt concentration for a 10-year time step, whereas, for 20-year and 30-year, the percentage decrease was not higher than $2 0 \%$ . 

# Scenario 4: Installation of injection wells

The number of BWs was 5 in the initial model setup, and the same number of injection wells (IWs) was placed uniformly along the coastal boundary. IWs act as the groundwater system’s source, adding water to the aquifers and increasing the total water volume. IWs were placed in the exact location where we placed extra BWs and marked as BW′, as shown in Fig. 1. The volume of water injected into the aquifer was 12,000 m3 /day and was constant for the 30-year stress period. The plan view of the simulated results of this scenario is shown in Fig. 3(b-10 to b-30). The results were compared with the controlled simulated results. Adding IWs shows signifcant changes in saltwater fow into the aquifer system. The continuous pumping using PWs and injecting using IWs did not allow the saltwater to reach PWs 13, 14, and 15, even after 30 years. 

The side view of ML 1 was also captured to see the saltwater movement after adding IWs, and the results are shown in Fig. 4(e-10 to e-30). The results indicate that the salt water did not reach ML 1 for 10–20-30- year steps. Moreover, the brackish water zones were also formed, as shown on the far left side of all bars in the side view for this scenario. The IWs signifcantly reduced the salt concentrations around the surrounding area. It forms a barrier, and approximately within $1 ~ \mathrm { k m }$ of range, the saltwater does not come close to the PWs. 

The salt concentrations were also recorded at various MLs after simulating the model using SEAWAT modules. The simulated results from this scenario were compared with the initial results. The salt concentrations for 10 MLs from this scenario and the controlled salt concentrations are shown in Fig. 5d. MLs 1–5 and 10 showed the changes, whereas MLs 6–9 had salt concentrations of $\approx 0 ~ \mathrm { k g } / \mathrm { m } ^ { 3 }$ . The salt concentration for all 3-time steps at ML 1 was $0 . 0 0 0 6 7 ~ \mathrm { k g / \Omega }$ $\mathrm { m } ^ { 3 }$ . A signifcant $9 9 . 9 9 \%$ decrease in the salt concentration was noted compared with the initial simulated salt concentrations. Similar results were noted at ML 2 and ML 4. ML 3 had an $8 6 . 3 1 \%$ decrease for a 10-year time step, whereas the 20-year time step showed a 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/7df9c054-b273-4678-b578-e52b72975594/641d4ccbf202a42fde3c506c095f3e7732fb9d423228f1ab88fe692e7d9f3c64.jpg)


Fig. 4 (a-10–a-30), (b-10–b-30), (c-10–c-30), (d-10–d-30),◂ (e-10–e-30) and (f-10–f-30) show the side view of the simulated results of saltwater intrusion at monitoring location 1 for the controlled area, the addition of barrier wells (scenario 1) and increasing the hydraulic conductivities and porosities (scenario 2), changing recharge (scenario 3), the addition of injection wells (scenario 4) and increasing the hydraulic heads (scenario 5), respectively. The -10, -20 and -30 represent the time steps 10, 20 and 30 years, respectively 

$1 3 . 5 9 \%$ decrease, and the 30-year time step showed a $0 . 9 8 \%$ decrease. ML 10 showed an $8 . 6 \%$ decrease in salt concentrations at 10-year time steps, whereas it did not show signifcant variations in the salt concentrations for 20- and 30-year time steps. 

# Scenario 5: Increasing the hydraulic head

The hydraulic head was raised on the coastal boundary by $5 \textrm { m }$ . The fnal coastal head values for the eastern and western nodes were $1 8 6 \mathrm { ~ m ~ }$ , respectively. The other head values of other boundaries remained the same. Also, other hydrogeological parameters remained the same. Initially, the head was raised by 1 m. However, no signifcant change was noted in the simulated results. Hence, it was raised by a signifcant amount in this scenario. The plan view of the simulated results is shown in Fig. 3(c-10 to c-30). The current result from this scenario was compared with the initial simulated results. The results indicate that raising the head on the coastal boundary allows the saltwater to fow more easily into the model domain or the aquifer. All 3-time steps, 10–20-30-year, showed that saltwater had moved further into the model domain when compared with the model where the heads were not raised. 

The side view of the saltwater movement was also viewed at ML 1, and the results are shown in Fig. 4(f-10 to f-30). The bars from 4(a-10 to a-30) diferentiate the salt concentrations at all 3-time steps. More saltwater has moved into the model domain, as shown from the side view as well. On the seaward of ML 1 grids, the salt concentrations at all 3-time steps show a considerable salt concentration of $3 9 . 5 ~ \mathrm { \ k g } / \mathrm { m } ^ { 3 }$ marked in red. Increasing the hydraulic head shows signifcant changes in the salt concentration compared with other scenarios, as shown in Fig. 4. 

Similar to other scenarios, after changing the head values at the coastal boundary, the simulation was performed using the SEAWAT module. The new 

simulated salt concentrations were compared with the initial simulated salt concentrations at various locations in the study area. Salt concentrations at 10 MLs were compared using bar graphs, as shown in Fig. 5e. The salt concentrations at MLs 1–5 and 10 were signifcant, whereas the salt concentrations at ML 6 were slightly signifcant only for the 30-year time step. MLs 7–9 had salt concentration values of $\approx 0 ~ \mathrm { k g } / \mathrm { m } ^ { 3 }$ . The salt concentration at ML 1 at 10–20-30-year steps increased by $4 . 9 3 \%$ , $0 . 7 9 \%$ and $0 . 8 1 \%$ , respectively. At ML 2, the salt concentration for a 10-year tie step was $\approx 0 ~ \mathrm { k g } / \mathrm { m } ^ { 3 }$ , whereas, with time, the salt concentration at a 20-year time step increased by $6 3 . 9 \%$ compared with the initially simulated salt concentrations at these locations. However, a slight increase in the concentration was noted for the 30-year time step for ML 2. 

The concentration at ML 3 for a 10-year time step was $4 . 0 1 ~ \mathrm { \ k g / m ^ { 3 } }$ , whereas the controlled simulated concentration was $0 . 0 0 0 5 3 ~ \mathrm { k g } / \mathrm { m } ^ { 3 }$ . For 20-year and 30-year time steps, the concentration increased by $1 1 . 7 8 \%$ and $2 . 1 9 \%$ , respectively. For ML 4 at 10–20- 30-year time steps, the salt concentration increased by $6 0 7 \%$ , $4 . 6 6 \%$ and $2 . 1 8 \%$ , respectively. For ML 5 at 10–20-30-year time steps, the salt concentration increased by $7 0 1 \%$ , $5 . 9 4 \%$ and $2 . 4 7 \%$ , respectively. For ML 6, the concentration at the 30-year time step was $0 . 8 9 \mathrm { k g } / \mathrm { m } ^ { 3 }$ , whereas, at other time steps, it was ≈ $0 ~ \mathrm { k g } / \mathrm { m } ^ { 3 }$ . The ML 10 showed fewer variations in the concentrations for this scenario. However, the concentrations were increased by $1 2 . 8 6 \%$ , $1 . 6 2 \%$ , and $1 . 7 0 \%$ for the 10–20-30-year time steps, respectively. 

# Scenario 6: Changing the model grid size

The initial grid size for developing the numerical simulation model was $5 0 ~ \mathrm { m } \times 5 0 ~ \mathrm { m }$ . In this scenario, two diferent grid sizes were used to discretise the model domain. Firstly, the grid size was reduced to $2 5 ~ \mathrm { m } \times 2 5 \mathrm { ~ m ~ }$ , and the salt concentrations at 10 MLs were recorded. Secondly, the grid size was increased to $1 0 0 \ \mathrm { m } \times 1 0 0 \ \mathrm { m }$ , and the salt concentrations were again recorded for all MLs. The diferent salt concentrations at two diferent grid sizes were compared with the $5 0 \mathrm { m } \times 5 0 \mathrm { m }$ grid salt concentrations. The box-andwhisker plot was produced to compare all three gridsize sensitivities, and the results are shown in Fig. 6a. 

The box-and-whisker plot for all three grid sizes at 10–20-30-year time steps for 10 MLs is plotted side by side. For the 10-year time step, the mean values 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/7df9c054-b273-4678-b578-e52b72975594/fd2d5c8b347373538ed87437a8f282ccdaffb73cb1e6303ad03a2eed729bbc69.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/7df9c054-b273-4678-b578-e52b72975594/b882308386af8c3e6375a1dedd55b1438ff0e8533d116235a03615e0e3de9847.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/7df9c054-b273-4678-b578-e52b72975594/965a5c49dccea05c18bf329d3c87324415741c0dc1e8243967601fbfe84ae7c4.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/7df9c054-b273-4678-b578-e52b72975594/f049068537aa3eff6adb683454df9f941782cd4c6d0a2a522406349897df3fcb.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/7df9c054-b273-4678-b578-e52b72975594/15764d269694dad4d76a8027354af6a07b12fe936fe9f8158a1fbb6a790c79b5.jpg)


Fig. 5 a–e show the comparison of simulated salt concentra-◂ tions at various monitoring locations for the controlled area against the addition of barrier wells (scenario 1), increasing the hydraulic conductivities and porosities (scenario 2), changing recharge (scenario 3), the addition of injection wells (scenario 4) and increasing the hydraulic heads (scenario 5), respectively 

for $2 5 ~ \mathrm { m } \times 2 5 ~ \mathrm { m }$ , $5 0 ~ \mathrm { m } \times 5 0 ~ \mathrm { m }$ and $1 0 0 \ \mathrm { m } \times 1 0 0 \ \mathrm { m }$ are $1 6 . 0 3 ~ \mathrm { k g } / \mathrm { m } ^ { 3 }$ , $1 1 . 3 8 ~ \mathrm { k g } / \mathrm { m } ^ { 3 }$ and $1 2 . 0 7 ~ \mathrm { k g } / \mathrm { m } ^ { 3 }$ , respectively. For the 20-year time step, the mean values for $2 5 ~ \mathrm { m } \times 2 5 \mathrm { ~ m ~ }$ , $5 0 ~ \mathrm { m } \times 5 0 \mathrm { ~ m ~ }$ and $1 0 0 \ \mathrm { m } \times 1 0 0 \ \mathrm { m }$ are $3 3 . 6 8 ~ \mathrm { k g } / \mathrm { m } ^ { 3 }$ , $2 9 . 4 0 ~ \mathrm { k g } / \mathrm { m } ^ { 3 }$ and $2 9 . 4 5 ~ \mathrm { k g } / \mathrm { m } ^ { 3 }$ , respectively. For the 30-year time step, the mean values for $2 5 ~ \mathrm { m } \times 2 5 \mathrm { ~ m ~ }$ , $5 0 \ \mathrm { m } { \times } 5 0 \ \mathrm { m }$ and $1 0 0 \ \mathrm { m } \times 1 0 0 \ \mathrm { m }$ are $3 4 . 9 9 ~ \mathrm { \ k g } / \mathrm { m } ^ { 3 }$ , $3 2 . 5 8 ~ \mathrm { \ k g } / \mathrm { m } ^ { 3 }$ and $3 2 . 5 9 ~ \mathrm { \ k g } / \mathrm { m } ^ { 3 }$ respectively. Moreover, one outlier was noted for the $2 5 ~ \mathrm { m } \times 2 5 ~ \mathrm { m }$ grid at a 20-year time step. This outlier was from ML 2, with a value of $2 7 . 7 9 ~ \mathrm { k g } / \mathrm { m } ^ { 3 }$ . All other values were within the 34 to $3 5 \mathrm { k g } / \mathrm { m } ^ { 3 }$ range. 

The regression correlation between the $2 5 \mathrm { m } \times 2 5 \mathrm { m }$ , $5 0 \ \mathrm { m } { \times } 5 0 \ \mathrm { m }$ and $1 0 0 \ \mathrm { m } { \times } 1 0 \ 0 \ \mathrm { m }$ grid size and the changes in the concentrations at each MLs were also analysed, and the results are shown in Fig.  6b, c. The correlation between the $5 0 ~ \mathrm { \ m } { \times } 5 0 \mathrm { ~ \ m }$ and $1 0 0 \mathrm { m } \times 1 0 0 \mathrm { m }$ grid shows that for 10–20-30-year time steps, the coefcient of determination $( R ^ { 2 } )$ value was 0.986, 0.999 and 0.987, respectively. Moreover, the correlation between the $5 0 ~ \mathrm { m } \times 5 0 ~ \mathrm { m }$ and $2 5 ~ \mathrm { m } \times 2 5 ~ \mathrm { m }$ grid shows that for 10–20-30-year time steps, $R ^ { 2 }$ value was 0.913, 0.961 and 0.434, respectively. The low value of $R ^ { 2 }$ was observed for the correlation between the 30-year salt concentrations of $5 0 \ \mathrm { m } { \times } 5 0 \ \mathrm { m }$ and 25 $\mathrm { m } \times 2 5$ m. However, the average percentage change between the two sets of concentrations at ML 1–5 and 10 was $7 . 4 9 \%$ . Moreover, the time taken by the model to converge for $2 5 ~ \mathrm { m } \times 2 5 ~ \mathrm { m }$ , $5 0 ~ \mathrm { m } \times 5 0 ~ \mathrm { m }$ and $1 0 0 \ \mathrm { m } \times 1 0 0 \ \mathrm { m }$ were $5 7 \ \mathrm { m i n }$ , 5  min and 1  min, respectively. 

# Scenario 7: Multi-species contaminant transport

The numerical simulation model was made more complex by adding two contaminants towards the northern and eastern sides of the model domain, as shown in Fig. 1. An industrial dumping site was at the northern side of the model domain, and some fuids were leaking into the ground due to the cracks in the industrial concrete dump. Similarly, there was a big automotive 

workshop towards the eastern side of the study area, near river 1. The automotive workshop does car servicing, and due to improper disposal of automotive engine oil, some leak into the ground. For this scenario, we used SEAWAT to simulate the leachate from the industrial dump site and oil leakage from the automotive workshop into the illustrative study area. The parameters used to solve the coupled fow and transport equations for two diferent species are given in Table 3. 

The stress period for leachate and oil contaminants was 30 years. Simultaneously solving the fow and transport equations at every node, the SEAWAT simulated the multi-species contaminants, and the results are shown in Fig. 7. Figure 7 (a-15 and a-30) are the simulated results for leachate at 15-year and 30-year time steps, respectively. As the stress period increases, the leachate spreads and moves with the groundwater fow in the unconfned aquifer. The leachate reached PW3 after 30  years and contaminated the well with a leachate concentration of $\approx 6 0 0 ~ \mathrm { k g / }$ $\mathrm { m } ^ { 3 }$ . Similarly, Fig.  7 (b-15 and b-30) are the simulated results for engine oils at 15-year and 30-year time steps, respectively. Parts of river 1 and PW11 were slightly contaminated at a 15-year time step with engine oils. However, at a 30-year time step, the parts of river 1, PW11 and PW6 were highly contaminated with engine oils. The concentration of oil at PW6 and PW11 was $4 5 0 \mathrm { k g } / \mathrm { m } ^ { 3 }$ and $2 8 3 \mathrm { k g } / \mathrm { m } ^ { 3 }$ , respectively. 

Leachate and engine oil were initially simulated with advection, dispersion, sources and sink packages from MT3DMS modules. However, in reality, some solutes get sorbed and dissolved into the groundwater system. Hence, we also included chemical reaction packages in MT3DMS, and the results are shown in Figs. 7 (a-15-s to b-30-s), where -15–30 indicates the time steps and -s indicates the inclusion of sorption in the simulated results. Sorption is when the liquid contaminants get attached to the charged soil particles. The bond between the ions can be weak or covalent bonds. The sorption process makes the contaminants travel and disperse at much slower rates. Figure  7 (a-15-s and a-30-s) demonstrate sorption. Including the sorption process, the water from PW3 is safe even after 30-year time steps. Similarly, Fig. 7 (b-15-s and b-30-s) demonstrate the sorbed oil in the aquifer. After 30 years, the PW6 was not afected. However, the engine oil has reached near PW11, and after a few more years, it will contaminate the well. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/7df9c054-b273-4678-b578-e52b72975594/42ca5e4204c9eb5be804d5bc5d408b1f2faa3f9f4f834289752e2717f9435c56.jpg)



□10-Yr.25mx25m



10-Yr.50mx50m



10-Yr.100mx100m



20-yr.25mx25m



20-Yr. 50mx50m



20-yr.100mx100m



30-Yr.25mx25m



30-Yr.50mx50m



Monitoring Locations


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/7df9c054-b273-4678-b578-e52b72975594/f288ef8a64f6c1500b9dc403f98e9e4c307f880fe4eb6918f49a23f27a78b3b8.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/7df9c054-b273-4678-b578-e52b72975594/686f5dbc06db28d5c13e5ed5cd97d1b782648df4caf6c0d80bf33a231528653b.jpg)


Fig. 6 a–c shows the box plot of simulated salt concentrations◂ obtained by using diferent grid sizes, the linear correlation of $1 0 0 \ \mathrm { m } \times 1 0 0 \ \mathrm { m }$ and $5 0 ~ \mathrm { m } \times 5 0 \mathrm { ~ m ~ }$ grid results, and the linear correlation of $5 0 ~ \mathrm { m } \times 5 0 ~ \mathrm { m }$ and $2 5 ~ \mathrm { m } \times 2 5 ~ \mathrm { m }$ grid results, respectively 

# Discussion

The SWI in the coastal aquifer is a signifcant concern for PICs. To manage and control the SWI, an illustrative study area in the context of PICs was considered for this study. Diferent scenarios were tested that afect the SWI in coastal aquifers. The scenarios presented in this study were the frst for PICs. Moreover, the multispecies contaminants were modelled to see how they afect the freshwater wells. Based on these scenarios, the governing bodies can draft and implement the SWI and other contaminant management policies. 

The scenarios that efectively showed the decline in SWI in coastal aquifers were increasing the injection wells (IWs) and the aquifer’s recharge. The salt concentration and SWI are highly sensitive to hydraulic conductivity as well. The increase in barrier wells (BWs) was also helpful in controlling the SWI. Armanuos et  al. (2020) studied how the BWs control SWI in sloping unconfned aquifers and found that BWs are very efective in facilitating the retreat of SWI in coastal aquifers. Similarly, our results also indicate that SWIs are controlled by adding BWs. However, the placement of barrier wells has to be carefully considered. In the current study, we uniformly placed the BWs in the model domain, which reduced the SWI in some areas, whereas some areas had increased SWIs. 

The BWs simulated results in plan view showed that the hydraulic gradient is towards the sea. Hence, the saltwater moves away from the BWs and fows in a different direction, eventually causing the concentrations at MLs to increase. However, in other locations, the salt concentrations have decreased. Therefore, introducing BWs and the placement of BWs into the model domain is essential. Hence, we can simulate the best possible locations for placing and digging BWs to prevent the SWI and contaminating the freshwater wells using trial-and-error methods. Optimization methods can also be used to fnd the optimal locations of BWs that can manage the SWIs; however, we have not included this component in this limited study. Therefore, the placement of barrier wells is essential if we 

want to use BWs to control SWI in coastal aquifers. However, BWs sometimes remove more freshwater than salty water, decreasing freshwater resources (Pool & Carrera, 2010). Also, the disposal of abstracted saline water can also become an issue (Kumar, 2006). 

Adding the injection wells (IWs) can efectively control the SWI if placed in the correct locations. IWs can reduce the SWI and change the saline water fow directions. However, we can place the injection wells near the toe once we know the toe of the saltwater wedge through modelling. Luyun and Momii (2011) reported that IWs would be more efective if placed at the saltwater wedge’s toe. The authors also reported that deeper barrier penetration and closer to the coast would efectively control SWI. Similarly, in our study, our modelled results showed that the BWs and IWs placed closer to the coast and near the toe of the saltwater wedge efectively reduced salt concentrations in various monitoring location wells (MLs). However, the addition of BWs and IWs can be costly and time-consuming. 

The recharge is also a vital boundary condition that needs to be considered when modelling and pumping groundwater. Sometimes the recharge can be the only source to the system that can keep the freshwater volume within limits and prevent the wells from drying up. In one of the scenarios, we increased the recharge of the entire model domain by $5 0 \%$ , and the results were quite fascinating. The salt concentration at various MLs was reduced. Hence increasing the recharge reduces the SWI. Similar results were also reported by Motallebian et al. (2019) and Hussain et al. (2019). 

The model sensitivity of hydraulic conductivity and porosities was also tested, where it was found that the higher the hydraulic conductivity, the lesser the saltwater moves into the model domain. We also reduced the hydraulic conductivities and simulated the results. It showed that the SWI encroachment into the model domain was increased. The increase was shown because the hydraulic gradient was from the northern side of the model to the southern side (coastal boundary). The head was lower in the coastal boundary. Hence, the saltwater travelled less if we increased the hydraulic conductivity. Also, the higher amounts of pumping enabled a lot of drawdowns, which must have reduced the SWI rates. However, once we changed the head of the coastal side to be higher than the northern boundary, the results were the opposite. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/7df9c054-b273-4678-b578-e52b72975594/667ccf91a39b177eed8aa842735a1df60ded86f224ef5b7fa2efe0afa2b96352.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/7df9c054-b273-4678-b578-e52b72975594/fbea265a461a6cbfcddf126b71a88ea9c3b0dbe1bec9dc8849b4fe5e86e31a05.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/7df9c054-b273-4678-b578-e52b72975594/90885ceb6b8b3d924fc522ec5d2da6059f1fe0778c5f77486f9d8dd91ab6205d.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-09/7df9c054-b273-4678-b578-e52b72975594/2e0917160ad3a7f4373cdc78fb4ad8b79828be7fd63efb735f83b961831df33d.jpg)



Fig. 7 (a-15–a-30) shows the leachate concentrations for 15- and 30-year time steps; ( - – - ) shows the leachate concentrations for 15- and 30-year time steps after sorption and chemical reactions. (b-15–b-30) shows the engine oil concen-



trations for 15- and 30-year time steps; (b-15 s–b-30 s) shows the engine oil concentrations for 15- and 30-year time steps after sorption and chemical reactions


In our study, we found that if the hydraulic gradient is from land-ocean and has signifcant pumping wells, increasing the hydraulic conductivity will decrease the SWI. If the hydraulic gradient is from ocean-land and has signifcant pumping wells, increasing the hydraulic 

conductivity will increase the SWI. The increased hydraulic conductivities resulted in higher SWI, and decreased hydraulic conductivities reduced SWI. The reduction in SWI by reducing the hydraulic conductivities was also reported by Dror et  al. (2004) and 

Strack et al. (2016). Both these studies used laboratory experiment set-ups. Hence, in our study, we have used numerical models to demonstrate similar effects. 

Moreover, the hydraulic gradient plays a vital role in SWI encroachments, as shown in our results. During the initial model design, modellers must carefully incorporate the hydraulic head values based on the feld observations. This will help to provide better arguments on whether to increase or decrease the hydraulic conductivities to control the SWI. Hydraulic conductivities can be artifcially increased or decreased by injecting the compressed air into the soil consisting of the coastal aquifers (Dror et al., 2004). Christiansen (1944) earlier reported that the trapped air can signifcantly reduce the hydraulic conductivities, whereas the loss of trapped air can signifcantly increase the hydraulic conductivities of soil. Changing the hydraulic conductivities will have signifcant efects on SWI in coastal aquifers. 

Climate change and sea-level rise (SLR) were also considered in this study, where the hydraulic heads of the coastal side were increased due to increasing sea levels. The global projected SLR is $\approx 0 . 3 \mathrm { ~ m ~ }$ by the year 2050 (Rebecca, 2022). Initially, we increased our heads by adding $0 . 3 \mathrm { ~ m ~ }$ to the coastal heads, then increasing it by $1 \textrm { m }$ . The results did not show signifcant variations in the salt concentrations at various MLs if the heads were increased to 1 m. Loaiciga et  al. (2011) also tested the SLR scenarios within $0 . 5 { - } 1 \mathrm { ~ m ~ }$ and reported that SLR would have minor contributions to SWIs. However, to see the actual SWIs due to SLR, we increased the heads by 5 m, and then the SWI was signifcant. Increasing the heads on the coastal boundaries allows more SWI encroachments into the model domain. Therefore, an increase in sea level by a signifcant amount only contributes to SWI. However, at the current global SLR projections, the SWIs are not signifcant. Hence, climate change and SLR may increase the SWIs for coastal aquifers in the future. 

The sensitivity of grid size to the fnal model simulated results was also tested. Changes in grid size (discretisation) do infuence numerical simulation results. Therefore, it is essential to ensure that discretisation does not vary the simulation results by more than an acceptable (e.g., $5 \mathrm { - } 1 0 \%$ ) range. The current results revealed that if we increase or decrease the grid size, the simulated results did not vary more than $1 0 \%$ . However, the computational burden was 

increased when the grid size was decreased. It took approximately 57 min for the model to converge. The grids have to be selected based on the accuracy of model convergence, computational time, and outputs should not vary much. Moreover, according to Barnett et al. (2012), if the grids are refned locally, the increase in node spacing or grid size between adjacent elements must be maintained in limits to avoid computational burdens with signifcant contrasts in cell size. The authors also stated that as a rule of thumb, a factor of 1.5 should be kept as the maximum ratio of the volumes of neighbouring cells. Hence, for the current study, $5 0 \mathrm { m } \times 5 0 \mathrm { m }$ cells were ideal in computations. 

Studies on multi-species contaminant using SEA-WAT in PICs have not been done so far. Also, to the best of our knowledge, very few studies have been conducted showing SWI and other contaminants. However, this is the frst study where SWI and the other two species are modelled using SEAWAT. In the current study, we used salt, leachate and engine oils as contaminants and modelled them using dispersion, advection and chemical reaction packages inbuilt the latest version of SEAWAT. We were trying to model the three species afecting the freshwater lens with time. The saltwater intrusion, leachate and engine oil plumes were clearly shown in the results section. However, as shown in our results, sorption and adsorption rates were also added to the leachate and engine oils, which reduced the plume size. Al-Hashimi et al. (2021) reported that sorption, adsorption and other chemical reactions reduce the contaminations and can help in remediations. 

# Conclusion

The groundwater modelling for an illustrative study area in the context of Pacifc Island countries (PICs) is presented in this paper. Actual aquifer and pumping locations were treated as the illustrative study area because the hydraulic head and enough pumping data were unavailable to calibrate and validate the model. However, some of the hydrogeologic parameters and boundary conditions were realistic. The multi-species solute and heat transport module SEAWAT was used to model the study area. Seven diferent scenarios were tested using SEAWAT. The scenarios presented here and the diferent sensitivity analysis conducted in this study have never been conducted for PICs. The 

model and the simulated results were sensitive to various parameters presented in this study. The main aim of the scenario testing was to manage or control the saltwater intrusion into the current coastal aquifer. 

The scenarios that provided the best saltwater intrusion management strategies were using injection wells to pump freshwater near the toe of the saltwater wedge, increasing the recharge of the system, using barrier wells and decreasing or increasing the hydraulic conductivities. The hydraulic gradient will determine whether to increase or decrease the hydraulic conductivities to manage SWI. The location of placing the barrier wells is essential, and it can be achieved by placing the wells within the model domain using the trial-and-error method and simulating the lowest salt concentrations at various monitoring locations and pumping wells. Furthermore, the sea-level rise by 0.3 to 1 m did not substantially impact SWI encroachments. Moreover, it is essential to ensure that changes in the grid size do not vary the simulation results by more than an acceptable $( 5 - 1 0 \% )$ range. 

Multi-species contaminants can be modelled using SEAWAT, and diferent packages can be used to see the fow, direction and size of the contaminant plumes. We established that the application of advection, sorption, adsorption and other chemical reactions slows the fow velocity and direction of the contaminant plumes. The limitations of this study were that we did not have feld hydraulic head, pumping and water concentrations at various locations. We could have calibrated and validated our model if we had these data. However, PICs do not have all the required data to develop a numerical model using SEAWAT. Moreover, PICs do not have data for other contaminants like engine oil and leachate. PICs need funding and expertise for ground-level work in setting up the groundwater monitoring equipment. Hence, with the feld data, we can provide better saltwater intrusion and other contaminant management strategies for PICs. 

Author contribution Ashneel Sharan: conceptualization, investigation, methodology, writing—original draft, visualization; Bithin Datta: conceptualization, writing—review and editing, supervision; Alvin Lal: conceptualization, writing— review and editing, supervision. 

Funding Open Access funding enabled and organized by CAUL and its Member Institutions. 

Data availability The datasets used and/or analysed during the current study are available from the corresponding author on reasonable request. 

# Declarations

Consent to participate Not applicable. 

Consent for publication All the authors agree to publish. 

Competing interests The authors declare no competing interests. 

Open Access  This article is licensed under a Creative Commons Attribution 4.0 International License, which permits use, sharing, adaptation, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons licence, and indicate if changes were made. The images or other third party material in this article are included in the article’s Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included in the article’s Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a copy of this licence, visit http://creativecommons.org/licenses/by/4.0/. 

# References



Al-Hashimi, O., Hashim, K., Lofll, E., MaroltČebašek, T., Nakouti, I., Faisal, A., & Al-Ansari, N. (2021). A comprehensive review for groundwater contamination and remediation: Occurrence, migration and adsorption modelling. Molecules (basel, Switzerland), 26(19), 5913. https://doi. org/10.3390/molecules26195913 





Alley, W. M., Reilly, T. E., & Franke, O. L. (1999). Sustainability of groundwater resources. US Department of the Interior, US Geological Survey, Denver, Colorado. 





Armanuos, A. M., Al-Ansari, N., & Yaseen, Z. M. (2020). Underground barrier wall evaluation for controlling saltwater intrusion in sloping unconfned coastal aquifers. Water, 12, 2403. https://doi.org/10.3390/w12092403 





Barnett, B., Townley, L. R., Post, V., Evans, R. E., Hunt, R. J., Peeters, L., Richardson, S., Werner, A. D., Knapton, A., & Boronkay, A. (2012). Australian groundwater modelling guidelines, Waterlines report, National Water Commission, Canberra. Retrieved from https://www.groundwater. com.au/media/W1siZiIsIjIwMTIvMTAvMTcvMjFfND FfMzZfOTYwX0F1c3RyYWxpYW5fZ3JvdW5kd2F0ZX JfbW9kZWxsaW5nX2d1aWRlbGluZXMucGRmIl1d/ Australiangroundwater-modelling-guidelines.pdf 





Bosserelle, A., Jakovovic, D., Post, V., Rodriguez, S. G., Werner, A., &Sinclair,P.(2O15).Assessment of sea-level rise and inundation efects on Bonriki Freshwater Lens, Tarawa Kiribati - 





groundwater modelling report. Bonriki Inundation Vulnerability Assessment, ISBN: 978–982–00–0935–6, 1–167. 





Christiansen, J. E. (1944). Efect of entrapped air upon the permeability of soils. Soil Sciences., 58(5), 355–365. 





Cobaner, M., Yurtal, R., Dogan, A., & Motz, L. H. (2012). Three dimensional simulation of seawater intrusion in coastal aquifers: A case study in the Goksu Deltaic Plain. Journal of Hydrology, 464–465, 262–280. https://doi.org/ 10.1016/j.jhydrol.2012.07.022 





Dror, I., Berkowitz, B., & Gorelick, S. M. (2004). Efects of air injection on fow through porous media: Observations and analyses of laboratory-scale processes. Water Resources Research, 40(WO9203), 1–18. https://doi.org/10.1029/ 2003WR002960 





Falkland, T. (2002). From vision to action – towards sustainable water management in the Pacifc, Theme 1 Overview Report Water Resources Management, Pacifc Regional Consultation on Water in Small Island Countries, Sigatoka, Fiji, 29 July 2002–3 August 2002. 





Frankel, T. C. (2015). New NASA data show how the world is running out of water. Economic Policy, The Washington Post, June 16. https://www.washingtonpost.com/news/wonk/wp/ 2015/06/16/new-nasa-studies-show-how-the-world-isrunning-out-of-water/?variant=c44b726edf25a662. Accessed 20 October 2022. 





Guo, Q., Huang, J., Zhou, Z., & Wang, J. (2019). Experiment and numerical simulation of seawater intrusion under the infuences of tidal fuctuation and groundwater exploitation in coastal multilayered aquifers. Geofuids. https:// doi.org/10.1155/2019/2316271 





Guo, W., & Langevin, C. D. (2002). User’s guide to SEAWAT: a computer program for simulation of three-dimensional variable density groundwater fow. Techniques of waterresources investigations of the U.S. Geological survey, book 6, Chapter A7. 





Hagagg, K. H. (2019). Numerical modeling of seawater intrusion in karstic aquifer, Northwestern Coast of Egypt. Modeling Earth Systems and Environment, 5, 431–441. https://doi.0rg/10.1007/s40808-018-0549-3 





Hamed, Y., Hadji, R., Redhaounia, B., Zighmi, K., Baali, F., & Gayar, E. A. (2018). Climate impact on surface and groundwater in North Africa:a global synthesis of findings and recommendations. Euro-Mediterranean Journal for Environmental Integration, 3(25).  https://doi.org/10. 1007/s41207-018-0067-8. 





Hamidi, M. J. E. L., Larabi, A., & Faouzi, M. (2021). Numerical modeling of saltwater intrusion in the Rmel-Oulad Ogbane Coastal Aquifer (Larache, Morocco) in the climate change and sea-level rise context (2040). Water, 13, 2167. https://doi.org/10.3390/w13162167 





Hillel, D. (2000). Salinity management for sustainable irrigation integrating science, environment, and economics. Environmentally and socially sustainable development: rural development department, the World Bank, Washington 





Howard, K. F. (2015). Sustainable cities and the groundwater governance challenge. Environmental Earth Sciences, 73, 2543–2554. https://doi.org/10.1007/s12665-014-3370-y 





Hussain, M. S., Abd-Elhamid, H. F., Javadi, A. A., & Sherif, M. M. (2019). Management of Seawater Intrusion in Coastal Aquifers: A Review. Water, 11(12).  https://doi. org/10.3390/w11122467 





Kumar, C. P. (2006). Management of groundwater in saltwater ingress coastal aquifers. Groundwater Modelling and Management, 540–560. Retrieved from: https://www. angelfre.com/nh/cpkumar/publication/gwman.pdf 





Kumar, C. P. (2016). Modelling of seawater intrusion using SUTRA. Roorkee: National Institute of Hydrology. https:// doi.org/10.13140/RG.2.1.2857.0005. 





Lal, A., & Datta, B. (2017). Modelling saltwater intrusion processes and development of a multi-objective strategy for management of coastal aquifers utilising planned artifcial freshwater recharge. Modeling Earth Systems and Environment, 4, 111–126. 





Lal, A., & Datta, B. (2018). Multiple objective management strategies for coastal aquifers utilising new surrogate models. International Journal of GEOMATE, 15(48), 79–85. https://doi.org/10.21660/2018.48.7169 





Lal, A., & Datta, B. (2019). Optimal groundwater-use strategy for saltwater intrusion management in a Pacifc Island country. Journal of Water Resources Planning and Management, 145(9), 04019032. https://doi.org/10.1061/(asce) wr.1943-5452.0001090 





Langevin, C. D., Thorne Jr, D. T., Dausman, A. M., Sukop, M. C., & Guo, W. (2008). SEAWAT Version 4: a computer program for simulation of multi-species solute and heat transport [Report](6-A22). (Techniques and Methods, Issue. S. Geological. http://pubs.er.usgs.gov/publication/ tm6A22. Accessed 24 October 2022. 





Loaiciga, H. A., Pingel, T. J., & Garcia, E. S. (2011). Sea water intrusion by sea-level rise: Scenarios for the $2 1 ^ { \mathrm { s t } }$ Century. Groundwater, 50(1), 37–47. https://doi.org/10.1111/j. 1745-6584.2011.00800.x 





Luyun, R., Momii, K., & Nakagawa, K. (2011). Nakagawa Efects of recharge wells and fow barriers on seawater intrusion. Groundwater, 49, 239–249. https://doi.org/10. 1111/j.1745-6584.2010.00719.x. 





Michael, H. A., Post, V. E. A., Wilson, A. M., & Werner, A. D. (2017). Science, society, and the coastal groundwater squeeze. Water Resources Research, 53(4), 2610–2617. https://doi.org/10.1002/2017wr020851 





Motallebian, M., Ahmadi, H., Raoof, A., & Cartwright, N. (2019). An alternative approach to control saltwater intrusion in coastal aquifers using a freshwater surface recharge canal. Journal of Contaminant Hydrology, 222, 56–64. https://doi. org/10.1016/j.jconhyd.2019.02.007 





Pool, M., & Carrera, J. (2010). Dynamics of negative hydraulic barriers to prevent seawater intrusion. Hydrogeology Journal, 18, 95–105. https://doi.org/10.1007/s10040-009-0516-1 





Rebecca, L. (2022). Climate change: global sea level. NOAA, Climate. gov. https://www.climate.gov/news-features/understandingclimate/climate-change-global-sea-level#:~:text=Global% 20average%20sea%20level%20has,3.8%20inches)%20above% 201993%20levels. Accessed 1 November 2022. 





Roy, D. K., & Datta, B. (2020). Modelling and management of saltwater intrusion in a coastal aquifer system: A regionalscale study. Groundwater for Sustainable Development, 11, 1–12. https://doi.org/10.1016/j.gsd.2020.100479 





Sharan, A., Lal, A., & Datta, B. (2021). A review of groundwater sustainability crisis in the Pacifc Island countries: Challenges and solutions. Journal of Hydrology, 603, 1–15. https://doi.org/10.1016/j.jhydrol.2021.127165 





Sharan, A., Lal, A., & Datta, B. (2023). Evaluating the impacts of climate change and water over-abstraction on groundwater resources in Pacifc island country of Tonga. Groundwater for Sustainable Development, 20, 1–7. https://doi.org/10. 1016/j.gsd.2022.100890 





Strack, O. D. L., Stoeckl, L., Damm, K., Houben, G., Ausk, B. K., & de Lange, W. J. (2016). Reduction of saltwater intrusion by modifying hydraulic conductivity. Water Resources Research, 52, 6978–6988. https://doi.org/10. 1002/2016WR019037 





World Population Review. (2022). World population history/ world population projections. https://worldpopulationreview. com/. Accessed 2 July 2022. 





Zheng, C., & Wang, P. P. (1999). MT3DMS, a modular threedimensional multi-species transport model for simulation of advection, dispersion, and chemical reactions of contaminants in groundwater systems; documentation and user’s guide, contract report SERDP-99- 1. Vicksburg, MS: US Army Engineer Research and Development Center, p 169. 



Publisher’s note Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional afliations. 