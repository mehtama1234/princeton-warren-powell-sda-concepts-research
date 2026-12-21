# princeton-warren-powell-sda-concepts-research — Collection: raw-material

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-21`) | Files: 23

## Source: `raw-material/auto-ingested/ghadimi-stochastic-optimization-for-nonconvex-problems-feb-25.txt`

SOURCE_URL: https://warrenpowell.org/assets/papers/2019/02/Ghadimi-Stochastic-optimization-for-nonconvex-problems-Feb-25.pdf

=== PAGE 1/15 ===
Nonconvex Stochastic Optimization
Saeed Ghadimi
ORFE
ORFE 544
February 21, 2019
Saeed Ghadimi (ORFE) Nonconvex Stochastic Optimization February 21, 2019 1 / 14

=== PAGE 2/15 ===
Motivation and background
Problem of interest:
min
x∈X
f (x).
Assume that f : Rd → R is continuously diﬀerentiable and X ⊂ Rd is
a closed convex set.
Assume that exact information of f is not available. It can be given as
f (x) = E[F (x,ξ)].
Random vector ξ has distributions P supported on Ω ⊆ R¯d .
Saeed Ghadimi (ORFE) Nonconvex Stochastic Optimization February 21, 2019 2 / 14

=== PAGE 3/15 ===
Motivation and background
Why Nonconvex Stochastic Optimization?
Machine learning: nonconvex loss function or regularization
f (x) =
∫
Ω l(x,ξ)dP(ξ) + r (x)
Text analytics
A word to vector method to convert the text into numerical features
Skip-Gram
Continuous bag of words
A support vector machine (SVM)/neural network model to learn from
the features
Saeed Ghadimi (ORFE) Nonconvex Stochastic Optimization February 21, 2019 3 / 14

=== PAGE 4/15 ===
Motivation and background
Why Nonconvex Stochastic Optimization?
Machine learning: nonconvex loss function or regularization
f (x) =
∫
Ω l(x,ξ)dP(ξ) + r (x)
Text analytics
A word to vector method to convert the text into numerical features
Skip-Gram
Continuous bag of words
A support vector machine (SVM)/neural network model to learn from
the features
Saeed Ghadimi (ORFE) Nonconvex Stochastic Optimization February 21, 2019 3 / 14

=== PAGE 5/15 ===
Motivation and background
Why Nonconvex Stochastic Optimization?
Machine learning
Endogenous uncertainty
f (x) =
∫
Ω(x) F (x,ξ)dPx (ξ).
Nested stochastic optimization
Zeroth-order stochastic optimization
Hyperparameter tuning in machine learning
Simulation-based optimization
Saeed Ghadimi (ORFE) Nonconvex Stochastic Optimization February 21, 2019 4 / 14

=== PAGE 6/15 ===
Motivation and background
Hyperparameter tuning in machine learning
Google DeepMind has recently used to improve performance of the
AlphaGo to beat human professionals.
Saeed Ghadimi (ORFE) Nonconvex Stochastic Optimization February 21, 2019 5 / 14

=== PAGE 7/15 ===
Motivation and background
Simulation-based optimization
Noisy function evaluations are available through a simulation process.
Each simulation can be very expensive.
Many inventory-related problems in supply chains, ﬁnance, energy
storage ﬁt into this setting.
Saeed Ghadimi (ORFE) Nonconvex Stochastic Optimization February 21, 2019 6 / 14

=== PAGE 8/15 ===
Randomized Stochastic Gradient
Basic setting for stochastic optimization:
Objective function f is equipped with a stochastic ﬁrst-order oracle
(SFO).
Assumption
Given any x ∈ X , the SFO outputs a stochastic gradient G (x,ξ) such
that
a) E[G (x,ξ)] = ∇f (x),
b) E
[
‖G (x,ξ) −∇f (x)‖2] ≤σ2.
Saeed Ghadimi (ORFE) Nonconvex Stochastic Optimization February 21, 2019 7 / 14

=== PAGE 9/15 ===
Randomized Stochastic Gradient
Unconstrained problems:
Algorithm 1 Randomized Stochastic Gradient(RSG) Method
Input: Initial point x1, iteration limit N, stepsizes {γk }k≥1 and probability
mass function (PMF) PR (·) supported on {1,..., N}.
0. Generate a random integer R according to the PMF PR .
1. For k = 1,..., R:
Call the stochastic ﬁrst-order oracle for computing G (xk ,ξk ) and set
xk+1 = xk −γk G (xk ,ξk ).
Output xR .
Saeed Ghadimi (ORFE) Nonconvex Stochastic Optimization February 21, 2019 8 / 14

=== PAGE 10/15 ===
Randomized Stochastic Gradient
An ϵ-optimal point ¯x ∈ Rd : E[f (¯x) − f (x∗)] ≤ϵ.
No rate of convergence can be provided to ﬁnd an ϵ-optimal point,
when f is nonconvex.
An ϵ-stationary point ¯x ∈ Rd : E[‖∇f (¯x)‖] ≤ϵ.
Theorem
a) An ϵ-stationary point of the problem (in expectation) can be found
while the total number of calls to the SFO is bounded by O
( 1
ϵ4
)
.
b) Recall that this bound is in the order of O
( 1
ϵ2
)
to ﬁnd an ϵ-optimal
point of the problem, when f is convex.
Saeed Ghadimi (ORFE) Nonconvex Stochastic Optimization February 21, 2019 9 / 14

=== PAGE 11/15 ===
Randomized Stochastic Gradient
Algorithm 2 Two-phase RSG (2-RSG) Method
Input: Initial point x1, iteration limit N, sample size T , and conﬁdence
level Λ ∈ (0, 1).
0. Set S = ⌈log 2/Λ⌉.
1. Optimization phase:
For s = 1,..., S
Call the RSG method with input x1, iteration limit N, stepsizes
{γk } and probability mass function PR same as in RSG method.
Let ¯xs be the 

## Source: `raw-material/auto-ingested/orf-411-2018-syllabus.txt`

SOURCE_URL: https://warrenpowell.org/assets/papers/2023/04/ORF-411-2018-syllabus.pdf

=== PAGE 1/4 ===
ORF 411 
 
Sequential Decision Analytics and Modeling 
 
Fall, 2018 
 
Course description: Students will learn how to model and solve general sequential decision 
problems under uncertainty.  Sequential decision problems have five major 
components: states, decisions, exogenous information, transition function and 
objective function.  Decisions are made using policies, and students will learn 
a structured approach to developing effective policies. 
 
The course will be organized around a series of problems that are designed to 
bring out specific modeling features.  Some examples include active learning 
of belief models, lagged decision processes, and dynamic forecasts.  We will 
also address uncertainty modeling and quantification, and illustrating both 
policy search and lookahead policies.  The figure on the next page lists the 
problems, while the columns highlight the modeling issues for each problem, 
and the types of policies that will be considered.   
 
Key modeling elements will include: 
• Modeling physical, informational and belief states; forecasts. 
• Scalar and vector-valued decisions; static and lagged decisions. 
• Uncertainty modeling and quantification. 
• Model-based and model-free systems; belief transitions. 
• Modeling performance metrics; multiobjectives; risk. 
• The four classes of policies and policy evaluation. 
 
Instructor: Warren B. Powell (powell@princeton.edu) – Sherrerd Hall Rm 230 
 Office hours: By appointment (please send request via email). 
 
Teaching assistants: Grace Lee <gylee@princeton.edu> 
   Yongyi Guo <yongyig@princeton.edu> 
 
Web site: All course materials will be made available on Blackboard. 
 
Readings: The course will be centered on a new book, Sequential Decision Analytics and 
Modeling which will be available on Overleaf. 
 
Prerequisites: Students are expected to have a background in basic probability and statistics 
(ORF 245 or ORF 309).  While courses such as ORF 311, 360 and 418 are not 
prerequisites, this course will extend the type of material covered in these 
courses. 
 
Requirements: Problem sets (including attendance): 40 % 
 Midterm: 25 % 
 Take-home final: 35 %

=== PAGE 2/4 ===
ORF 411 
Sequential Decision Analytics 
Course outline 
2018 
 
 
Sept 12 –  Sample applications 
 Canonical framework 
 Asset selling illustration 
 
Sept 17 – Adaptive market planning – Policy function approximations 
 Derivative-based search 
 Stochastic gradients as a sequential decision problem 
 
Sept 19 - Recursive statistical modeling 
 Lookup tables, parametric models, (briefly nonparametrics) 
 
Sept 24 -  Learning diabetes medications – Cost function approximations 
 Derivative free stochastic search 
 Stepsize policies 
 
Sept 26 -  Derivative-free stochastic search – direct lookahead policies 
 Thompson sampling 
 Knowledge gradient 
 
Oct 1 - Multistep lookahead policies 
 Decision trees  
 Learning with a beta-bernoulli model 
 Stochastic shortest paths – Bellman’s equation 
 
Oct 3 -  Stochastic shortest paths with observed costs 
 Bellman’s equation with expanded state variable 
 The post-decision state variable 
 Approximate dynamic programming 
 
Oct 8 -  Dynamic shortest paths 
 Direct lookahead policies 
 
Oct 10 - Designing policies 
 Policy search vs. lookahead policies 
 The four classes of policies 
 
Oct 15 -  Energy storage I 
 Basic model 
 A policy function approximation for energy arbitrage 
 Derivative-based policy search

=== PAGE 3/4 ===
Oct 17 -  Energy storage II 
 A policy function approximation  
A cost function approximation 
Dynamic programming for energy storage: 
 Backward MDP 
 Backward ADP 
 Forward ADP 
A direct lookahead 
A parameterized direct lookahead 
 
Oct 22 - Midterm review 
 Air Liquide case study 
 
Oct 24 -  Midterm 
 
 
Fall break 
 
 
Oct 29 -  Energy systems modeling – Hugo Simao 
 Model of the PJM energy grid 
 Lagged decision processes 
 Modeling wind 
 Lookahead policy 
 
Nov 31 -  Modeling uncertainty 
 Empirical distributions 
 From general to normal and back 
 Time series models 
 Mean reversion 
 Jump diffusion 
 
 Hidden semi-Markov models 
 
Nov 5 -  Two-agent newsvendor problem 
 The two-agent newsvendor game 
 Basic model 
 Learning policies 
 
Nov 7 -  The beer game (in class game) 
 
Nov 12 -  Supply chain management for Pratt & Whitney 
 A parameterized lookahead policy 
 Policy search 
Types of uncer

## Source: `raw-material/auto-ingested/orf-411-lecture-notes-fall-2018-first-half.txt`

SOURCE_URL: https://warrenpowell.org/assets/papers/2019/03/ORF-411-lecture-notes-Fall-2018-First-half.pdf

=== PAGE 1/743 ===
.
ORF 411
Sequential decision analytics and modeling
Fall, 2018
Warren Powell
Princeton University
http://www.castlelab.princeton.edu 
© 2018 W.B. Powell

=== PAGE 2/743 ===
Week 0 - Wednesday
Introduction
© 2018 W.B. Powell Slide 2

=== PAGE 3/743 ===
Some administrative issues
© 2018 W.B. Powell Slide 3

=== PAGE 4/743 ===
Administration
Distribute course questionnaire
When to hold office hours?
» Monday afternoon and evening – how many cannot 
make one of these two slots.
» For the first problem set, we need to set up a session to 
introduce students who need it to github and the python 
library.  Please sign up on the doodle poll.  
Ask questions in class!!
© 2018 W.B. Powell

=== PAGE 5/743 ===
Illustrations of sequential decision 
problems
© 2018 W.B. Powell Slide 5

=== PAGE 6/743 ===
Learning the market in Africa
How do African consumers 
respond to energy pricing 
strategies for recharging cell 
phones?
» Cell phone use is widespread in 
Africa, but the lack of a reliable 
power grid complicates recharging 
cell phone batteries.
» A low cost strategy is to encourage 
an entrepreneurial market to 
develop which sells energy from 
small, low cost solar panels.
» We do not know the demand curve, 
and we need to learn it as quickly 
as possible.
© 2018 W.B. Powell

=== PAGE 7/743 ===
Roomsage.com
Robert Wojciechowski ‘98
© 2018 W.B. Powell

=== PAGE 8/743 ===
Revenue management
Earning vs. learning
» You want to maximize 
revenues, but you do not 
know how demand 
responds to price.
You earn the most with 
prices near the middle, but 
you do not learn anything.
You learn the most by sampling 
endpoints, but then you do not 
earn anything.

=== PAGE 9/743 ===
Health applications
Health sciences
» Sequential design of 
experiments for drug discovery
» Drug delivery – Optimizing the 
design of protective 
membranes to control drug 
release
» Medical decision making –
Optimal learning for medical 
treatments.
© 2018 W.B. Powell

=== PAGE 10/743 ===
Drug discovery
Optimizing the configuration of molecules
Design of effective policies can 
accelerate the search process for 
new drugs.
© 2018 W.B. Powell

=== PAGE 11/743 ===
Can we efficiently learn the accessible regions of an 
RNA molecule?
Accessibility of an RNA molecule
• The accessibility of a region of 
an RNA molecule mediates 
interaction with other molecules.
• Depends on how you define 
interactions, resulting in several 
methods for accessing 
accessibility.
• Mechanical
• Energetic
Mechanically 
accessible 
regionWell-
protected 
region = 
inaccessible
Image courtesy Adams et al., RNA (2004) 
A-C-C-G-U-A-C-U-G
Contreras Group, UT Austin© 2018 W.B. Powell

=== PAGE 12/743 ===
Binding Probe/Reporter Complex
New Methodology: attempt to bind probe/reporter complex with 
fluorescent marker. If bound, we observe strong fluorescence 
signal. 
Probe/Reporter 
complex
If probe can bind, 
we get fluorescence 
signal, indicating 
accessibility.
If a probe cannot 
bind, then we get no 
fluorescence signal, 
indicating 
inaccessibility.
Image courtesy Adams et al., RNA (2004) 
Contreras Group, UT Austin© 2018 W.B. Powell

=== PAGE 13/743 ===
Contreras Group, UT Austin
Use KG scores as a 
guideline to picking 
the next experiment.
The primer for this  
highest scoring probe 
need to be ordered
But we have this 
primer in stock, and 
it has a reasonably 
large KG value.
Knowledge Gradient scores
© 2018 W.B. Powell

=== PAGE 14/743 ===
© 2018 W.B. Powell Slide 14

=== PAGE 15/743 ===
Energy arbitrage
Battery arbitrage – When to charge, when to 
discharge, given volatile LMPs
© 2018 W.B. Powell

=== PAGE 16/743 ===
0.00
20.00
40.00
60.00
80.00
100.00
120.00
140.00
1 3 5 7 9 11 13 15 17 19 21 23 25 27 29 31 33 35 37 39 41 43 45 47 49 51 53 55 57 59 61 63 65 67 69 71
Grid operators require that batteries bid charge and 
discharge prices, an hour in advance.
We have to search for the best values for the policy 
parameters 
Discharge

Charge

Charge Dischargeand .

Policy function approximations
© 2018 W.B. Powell

=== PAGE 17/743 ===
Energy storage
How much energy to store in a battery to handle the 
volatility of wind and spot prices to meet demands?
© 2018 W.B. Powell

=== PAGE 18/743 ===
Energy usage management
Chilled water management at Princeton University
» Major issue is how much to store in chilled water tank
© 2016 W.B. Powell

=== PAGE 1

## Source: `raw-material/auto-ingested/orf-411-lecture-notes-fall-2018-second-half.txt`

SOURCE_URL: https://warrenpowell.org/assets/papers/2019/03/ORF-411-lecture-notes-Fall-2018-Second-half.pdf

=== PAGE 1/595 ===
.
ORF 411
Sequential decision analytics and modeling
Fall, 2018
Warren Powell
Princeton University
http://www.castlelab.princeton.edu 
© 2018 W.B. Powell

=== PAGE 2/595 ===
Fall break
© 2018 W.B. Powell Slide 2

=== PAGE 3/595 ===
Week 7 – Monday
SMART-ISO lecture
Hugo Simao
© 2018 W.B. Powell Slide 3

=== PAGE 4/595 ===
Week 7 – Wednesday
Uncertainty modeling
© 2018 W.B. Powell Slide 4

=== PAGE 5/595 ===
Modeling uncertainty
Types of uncertainty
© 2018 W.B. Powell Slide 5

=== PAGE 6/595 ===
Modeling uncertainty
Observational uncertainty
Prognostic uncertainty (forecasting)
Experimental noise/variability
Transitional uncertainty
Inferential uncertainty
Model uncertainty
Systemic exogenous uncertainty
Control/implementation uncertainty
Algorithmic noise
Goal uncertainty
Modeling uncertainty in the context of stochastic optimization 
is a relatively untapped area of research. 
© 2018 W.B. Powell

=== PAGE 7/595 ===
Modeling uncertainty
Types of uncertainty 
» Observational uncertainty – Errors in our observations 
of the state of the system:
• What is the CO2 content of the atmosphere?
• What is inventory of oil in the U.S.?
» Prognostic uncertainty – Uncertainty in the forecast of a 
future event.
• Forecasting demands
• Forecasting the weather
© 2018 W.B. Powell

=== PAGE 8/595 ===
Modeling uncertainty
Types of uncertainty
» Experimental noise – This is the variability that arises 
when running repeated experiments (either in a lab or in 
the field)
• Testing the impact of a new flu drug.
• Testing the effect of a new material on battery lifetimes
» Transitional uncertainty – We have a model of how a 
(presumably) deterministic system evolves, but there is 
still noise:
• Modeling the location of an aircraft moving at a certain speed 
from a known location.
• Predicting the time of arrival of a car at a downstream node
© 2018 W.B. Powell
1!(,)M ttttSSSx
 

=== PAGE 9/595 ===
Modeling uncertainty
Types of  uncertainty
» Inferential uncertainty
• Uncertainty in parameters estimated from observational data
• Sometimes known as diagnostic uncertainty which might arise 
in the context of estimating a condition such as disease or the 
reason for a malfunction (in an engine).  Such an assessment 
would an inference based on indirect observations.
» Model uncertainty – This is uncertainty about the 
model itself, which comes in two forms:
• Uncertainty about the structure of the model:
– Linear approximation of a nonlinear model
– Different sets of equations describing the climate
• Parameters characterizing the model
© 2018 W.B. Powell

=== PAGE 10/595 ===
Modeling uncertainty
Types of uncertainty
» Systemic exogenous uncertainty - Errors in the model 
of exogenous information that occur on long time 
scales:
• Modeling the effect of long-term drops in oil consumption due 
to conservation
• Modeling the effect of increased cloud cover due to climate 
change
© 2018 W.B. Powell
ttttW


Base signal (forecasted)
High frequency noise
Low frequency noise (“scenarios”)

=== PAGE 11/595 ===
Modeling uncertainty
Types of uncertainty 
» Control uncertainty
• You ask for      but you get 
• Wiley sets a wholesale price of $80, but Amazon sells at some 
random price above that (limits Wiley’s ability to set prices).
• You order 10 items, but only get 8 due to a stockout.
• You try to drive at 70 mph, but there is variability due to your 
inability to hold a speed perfectly, along with the effect of 
traffic.
• Uber would like 50 drivers on duty, but can only influence 
their behavior through surge pricing.
» Algorithmic uncertainty
• Run the same algorithm twice, and you may get different 
answers (depends on the algorithm and the nature of the 
compute environment).
© 2018 W.B. Powell
tx ttx


=== PAGE 12/595 ===
Modeling uncertainty
Types of uncertainty 
» Goal uncertainty
• There are many settings where decisions are being made by a 
group of people:
– Dispatchers for a trucking company
• What are we trying to achieve?
• Maximize revenue?  Minimize costs? Maximize profits?
• Best customer service?
•Lowest risk?
© 2018 W.B. Powell

=== PAGE 13/595 ===
Schneider National

=== PAGE 14/595 ===
Goal uncertainty
Uber
» Provides real-time, on-demand 
transportation.
» Drivers are encouraged to enter or leave 
the system using pricing signals and 
informational guidance.
Decisions:
» How to price to 

## Source: `raw-material/auto-ingested/orf-544-week-1-introduction-and-overview.txt`

SOURCE_URL: https://warrenpowell.org/assets/papers/2019/02/ORF-544-Week-1-Introduction-and-overview.pdf

=== PAGE 1/103 ===
.
ORF 544
Stochastic Optimization and Learning
Spring, 2019
Warren Powell
Princeton University
http://www.castlelab.princeton.edu 
© 2018 W.B. Powell

=== PAGE 2/103 ===
Week 1 - Monday
Introduction
© 2019 Warren Powell Slide 2

=== PAGE 3/103 ===
Sample applications
© 2019 Warren Powell Slide 3

=== PAGE 4/103 ===
My experience
Economics
» Analysis of SREC certificates 
for valuing solar energy 
credits.
» System for valuing 10-year 
forward contracts for 
electricity.
» Optimizing cash for mutual 
funds.
© 2019 Warren Powell

=== PAGE 5/103 ===
© 2019 Warren Powell Slide 5

=== PAGE 6/103 ===
Learning the market in Africa
How do African consumers 
respond to energy pricing 
strategies for recharging cell 
phones?
» Cell phone use is widespread in 
Africa, but the lack of a reliable 
power grid complicates recharging 
cell phone batteries.
» A low cost strategy is to encourage 
an entrepreneurial market to 
develop which sells energy from 
small, low cost solar panels.
» We do not know the demand curve, 
and we need to learn it as quickly 
as possible.
© 2019 Warren Powell

=== PAGE 7/103 ===
Drug discovery
Designing molecules
» X and Y are sites where we can hang substituents to change the 
behavior of the molecule
© 2019 Warren Powell

=== PAGE 8/103 ===
Drug discovery
We express our belief using a linear, additive QSAR model
»
»
0
  
ij ij
sites i substituents j
YX

Indicator variable for molecule .mm ij ij XX m
© 2019 Warren Powell

=== PAGE 9/103 ===
Drug discovery
Knowledge gradient versus pure exploration for 99 compoundsPerformance under best possible
Number of molecules tested (out of 99)
Pure exploration
Optimal learning
© 2019 Warren Powell

=== PAGE 10/103 ===
Health applications
Health sciences
» Sequential design of 
experiments for drug discovery
» Drug delivery – Optimizing the 
design of protective 
membranes to control drug 
release
» Medical decision making –
Optimal learning for medical 
treatments.
© 2019 Warren Powell

=== PAGE 11/103 ===
State-dependent applications
Materials science
» Optimizing payloads: reactive 
species, biomolecules, 
fluorescent markers, …
» Controllers for robotic scientist 
for materials science 
experiments
» Optimizing nanoparticles to 
maximize photoconductivity
© 2019 Warren Powell

=== PAGE 12/103 ===
E-commerce
Revenue management
» Optimizing prices to maximize 
total revenue for a particulate 
night in a hotel.
Ad-click optimization
» How much to bid for ads on the 
internet.
Personalized offer 
optimization
» Designing offers for individual 
customers.
© 2019 Warren Powell

=== PAGE 13/103 ===
Policy function approximations
Battery arbitrage – When to charge, when to 
discharge, given volatile LMPs
© 2019 Warren Powell

=== PAGE 14/103 ===
0.00
20.00
40.00
60.00
80.00
100.00
120.00
140.00
1 3 5 7 9 11 13 15 17 19 21 23 25 27 29 31 33 35 37 39 41 43 45 47 49 51 53 55 57 59 61 63 65 67 69 71
Grid operators require that batteries bid charge and 
discharge prices, an hour in advance.
We have to search for the best values for the policy 
parameters 
Discharge

Charge

Charge Dischargeand .

Policy function approximations
© 2019 Warren Powell

=== PAGE 15/103 ===
Policy function approximations
Our policy function might be the parametric 
model (this is nonlinear in the parameters):
charge
charge discharge
charge
1if 
(|) 0 if 
1if 
t
tt
t
p
XS p
p







Energy in storage:
Price of electricity:
© 2019 Warren Powell

=== PAGE 16/103 ===
Policy function approximations
Finding the best policy
» We need to maximize
» We cannot compute the expectation, so we run simulations:
Discharge
Charge


0
max ( ) , ( | )
T
t
ttt
t
FCSXS





 
© 2019 Warren Powell Slide 16

=== PAGE 17/103 ===
Energy storage
How much energy to store in a battery to handle the 
volatility of wind and spot prices to meet demands?
© 2019 Warren Powell

=== PAGE 18/103 ===
Planning cash reserves
How much money should we hold in cash given variable 
market returns and interest rates to meet the needs of a 
business?
Bonds
Stock prices
© 2019 Warren Powell

=== PAGE 19/103 ===
© 2019 Warren Powell Slide 19

=== PAGE 20/103 ===
© 2019 Warren Powell Slide 20

=== PAGE 21/103 ===
Electricity forward contracts
© 2019 Warren Powell

=== PAGE 22/103 ===
Fleet management
Fleet management problem
» Optimize the assignment of drivers to loads over

## Source: `raw-material/auto-ingested/orf-544-week-10-approximate-dynamic-prograrmming-and-q-learning.txt`

SOURCE_URL: https://warrenpowell.org/assets/papers/2019/05/ORF-544-Week-10-Approximate-dynamic-prograrmming-and-Q-learning.pdf

=== PAGE 1/148 ===
.
ORF 544
Stochastic Optimization and Learning
Spring, 2019
Warren Powell
Princeton University
http://www.castlelab.princeton.edu 
© 2018 W.B. Powell

=== PAGE 2/148 ===
Week 10 
Backward approximate dynamic programming
© 2019 Warren B. Powell

=== PAGE 3/148 ===
Backward MDP and the curse of 
dimensionality
© 2019 Warren B. Powell

=== PAGE 4/148 ===
Curse of dimensionality
The ultimate policy is to optimize from now on:
Ideally, we would like to replace the future contributions 
with a single value function:
Sometimes we can compute this function exactly!
  
*
11() argmax (,) ( )| , ttt x tt t t ttXS CSx V S Sx
*
''' 1
'1
( ) arg max ( , ) max ( , ( )) | | ,

 

   t T tt x tt t t t t tt tt X SCSx CSXSSSx
© 2019 Warren B. Powell

=== PAGE 5/148 ===
Curse of dimensionality
Energy storage with stochastic prices, supplies and demands.
wind
tE
grid
tP
tD
battery
tR
11
11
11
1
ˆ
ˆ
ˆ
wind wind wind
ttt
grid grid grid
ttt
load load load
ttt
battery battery
tt t
EEE
PPP
DDD
R RAx








1 Exogenous inputstW  State variabletS 
Controllable inputstx 
© 2019 Warren B. Powell

=== PAGE 6/148 ===
Curse of dimensionality
Bellman’s optimality equation
  11() min (,) ( (,, )| ttx tt tttttVS CS x VS S xW S
X 
wind
t
grid
t
load
t
battery
t
E
P
D
R






wind battery
t
wind load
t
grid battery
t
grid load
t
battery load
t
x
x
x
x
x





 
 
 
 
 
 
 
  
1
1
1
ˆ
ˆ
ˆ
wind
t
grid
t
load
t
E
P
D



 
 
 
 
  
These are the “three curses of dimensionality.”
© 2019 Warren B. Powell

=== PAGE 7/148 ===
Curse of dimensionality
Backward dynamic programming in one dimension
11 1
max
Step 0:  Initialize ( ) 0 for 0,1,...,100
Step 1:  Step backward , 1, 2,...
     Step 2: Loop over 0,1,...,100
          Step 3: Loop over all decisions ( )
              
TT T
t
ttt
VR R
tTT T
R
RRxR
 




100
max
1
0
 Step 4: Take the expectation over exogenous information:
                     Compute ( , ) ( , ) (min , ) ( )
               End step 4;
          End Step 3;
          Find 
W
tt tt t t
w
t
QR x CR x V R R x w P w
V


 
*
* ()max (,)
          Store ( ) arg max ( , ).  (This is our policy)
     End Step 2;
End Step 1;
t
t
txtt
tt x tt
RQRx
XR QRx



© 2019 Warren B. Powell

=== PAGE 8/148 ===
Curse of dimensionality

11Step 0:  Initialize ( ) 0 for all states.
Step 1:  Step backward , 1, 2,...
     Step 2: Loop over = , , ,   (four loops)
          Step 3: Loop over all decisions  (all dimensions)
  
TT
ttttt
t
VS
tTT T
SRDpE
x



111231
ˆˆˆ             Step 4: Take the expectation over each random dimension , ,
               Compute ( , ) ( , )
                                             , , ( , , ) ( ,
ttt
tt tt
MW
tttt
DpE
QS x CS x
VSSxW www Pww


123
*
100 100 100
23
000
*
,)
               End step 4;
          End Step 3;
          Find ( ) max ( , )
          Store ( ) arg max ( , ).  (This is our policy)
     End Step 2;
End Step
t
t
ww w
tt x tt
tt x tt
w
VS QSx
XS QSx





 1;
Dynamic programming in multiple dimensions
© 2019 Warren B. Powell

=== PAGE 9/148 ===
Curse of dimensionality
Notes:
» There are potentially three “curses of dimensionality” 
when using backward dynamic programming:
• The state variable – We need to enumerate all states.  If the 
state variable is a vector with more than two dimensions, the 
state space gets very big, very quickly.
• The random information – We have to sum over all possible 
realizations of the random variable.  If this has more than two 
dimensions, this gets very big, very quickly.
• The decisions – Again, decisions may be vectors (our energy 
example has five dimensions).  Same problem as the other two.
» Some problems fit this framework, but not very.  
However, when we can use this framework, we obtain 
something quite rare: an optimal policy.
© 2019 Warren B. Powell

=== PAGE 10/148 ===
Curse of dimensionality
Strategies for approximating value functions:
» Backward dynamic programming
• Exact using lookup tables
• Backward approximate dynamic programming:
– Linear regression
– Low rank approximations
» Forward approximate dynamic programming
• Approximation architectures
– Lookup tables
» Correlated beliefs
» Hierarchical
– Linear models
– Convex/concave
• Updating sch

## Source: `raw-material/auto-ingested/orf-544-week-11-approximate-dynamic-prograrmming-monotonicity-an.txt`

SOURCE_URL: https://warrenpowell.org/assets/papers/2019/05/ORF-544-Week-11-Approximate-dynamic-prograrmming-Monotonicity-and-convexity.pdf

=== PAGE 1/195 ===
.
ORF 544
Stochastic Optimization and Learning
Spring, 2019
Warren Powell
Princeton University
http://www.castlelab.princeton.edu 
© 2018 W.B. Powell

=== PAGE 2/195 ===
Week 11 
Forward approximate dynamic programming
© 2019 Warren B. Powell

=== PAGE 3/195 ===
Approximate dynamic programming
Exploiting monotonicity
© 2018 W.B. Powell Slide 3

=== PAGE 4/195 ===
Exploiting monotonicity
Monotonicity in dynamic programming
» There are many problems where the value function 
increases (or decreases) monotonically with all 
dimensions of a state variable:
» Operations research
• Optimal equipment replacement – Replace when a measure of 
deterioration exceeds some point
• Dispatching customers in a queue – Costs increase 
monotonically with the number of customers in the queue.  
Dispatch when the queue is over some number.
© 2019 Warren B. Powell
Queue length0
1Repair/ dispatch
Do nothing

=== PAGE 5/195 ===
Exploiting monotonicity
Monotonicity in dynamic programming (cont’d)
» Energy
• Buy when electricity price is below one number, sell when 
above another number:
• Value of energy in storage increases with amount being held 
(and perhaps price, speed of wind, demand, …)
© 2019 Warren B. Powell
Price0
1Sell
Do nothing
Buy -1

=== PAGE 6/195 ===
Exploiting monotonicity
Monotonicity in dynamic programming (cont’d)
» Health
• Dosage of a diabetes drug increases with blood sugar.
• Dosage of statins (for reducing cholesterol) increase as the 
cholesterol level increases (and also increases with age, 
weight).
» Finance
• The value of holding cash in a mutual fund increases with the 
amount of redemptions, stock indices, and interest rates.
• The value of holding an option increases with price and 
volatility. 
© 2019 Warren B. Powell

=== PAGE 7/195 ===
0.00
20.00
40.00
60.00
80.00
100.00
120.00
140.00
1 3 5 7 9 11 13 15 17 19 21 23 25 27 29 31 33 35 37 39 41 43 45 47 49 51 53 55 57 59 61 63 65 67 69 71
Bid is placed at 1pm, consisting of charge and 
discharge prices between 2pm and 3pm.
Discharge
1,2pm pmb
Charge
1,2pm pmb
Exploiting monotonicity
1pm 2pm 3pm
© 2019 Warren B. Powell

=== PAGE 8/195 ===
Exploiting monotonicity
The exact value function
© 2019 Warren B. Powell

=== PAGE 9/195 ===
Exploiting monotonicity
Approximate value function 
without monotonicity
© 2019 Warren B. Powell

=== PAGE 10/195 ===
Exploiting monotonicity
Maintaining monotonicity
© 2019 Warren B. Powell

=== PAGE 11/195 ===
Exploiting monotonicity
Maintaining monotonicity
© 2019 Warren B. Powell

=== PAGE 12/195 ===
Exploiting monotonicity
Maintaining monotonicity
© 2019 Warren B. Powell

=== PAGE 13/195 ===
Exploiting monotonicity
Maintaining monotonicity
© 2019 Warren B. Powell

=== PAGE 14/195 ===
Exploiting monotonicity
© 2019 Warren B. Powell

=== PAGE 15/195 ===
Exploiting monotonicity
Benchmarking
» M-ADP and AVI (no. of iterations)
© 2019 Warren B. Powell

=== PAGE 16/195 ===
Exploiting monotonicity
Observations
» Initial experiments using various machine learning 
approximations produced poor results (60-80 percent of 
optimal)
» Vanilla lookup table works poorly (within computing 
budgets that spanned days)
» Lookup table with monotonicity worked quite well
» We have run this algorithm on problems with up to 7 
dimensions (but that is our limit)
© 2019 Warren B. Powell

=== PAGE 17/195 ===
Backward ADP
Backward ADP for a clinical trial problem
» Problem is to learn the value of a new drug within a 
budget of patients to be tested.
» Backward MDP required 268-485 hours.
» Forward ADP exploiting monotonicity (we will cover 
thiss later) required 18-30 hours.
» Backward ADP required 20 minutes, with a solution 
that was 1.2 percent within optimal.
© 2019 Warren B. Powell

=== PAGE 18/195 ===
Approximate dynamic programming
Driverless EV problem
© 2018 W.B. Powell Slide 18

=== PAGE 19/195 ===
Driverless EV optimization
Current Uber logic:
» Show nearest 8 drivers.
» Contact closest driver to 
confirm assignment.
» If driver does not confirm, 
contact second closest driver.
Limitations:
» Ignores potential future 
opportunities for each driver.
© 2019 Warren B. Powell

=== PAGE 20/195 ===
Driverless EV optimization
Closest car…. but it 
moves car away from 
busy downtown area
and strands other car in 
low density area. 
Assigning car in less 
dense area allows closer 
car to handle 

## Source: `raw-material/auto-ingested/orf-544-week-12-lookahead-policies.txt`

SOURCE_URL: https://warrenpowell.org/assets/papers/2019/05/ORF-544-Week-12-Lookahead-policies.pdf

=== PAGE 1/219 ===
.
ORF 544
Stochastic Optimization and Learning
Spring, 2019
Warren Powell
Princeton University
http://www.castlelab.princeton.edu 
© 2018 W.B. Powell

=== PAGE 2/219 ===
Week 12 
Direct lookahead
© 2019 W.B. Powell

=== PAGE 3/219 ===
Direct lookahead
Modeling lookahead policies
» Lookahead policies solve a lookahead model, which is an 
approximation of the future.
» It is important to understand the difference between the:
• Base model – this is the model we are trying to solve by finding 
the best policy.  This is usually some form of simulator.
• The lookahead model, which is our approximation of the future 
to help us make better decisions now.
» The base model is typically a simulator, or it might be the 
real world.
© 2019 W.B. Powell

=== PAGE 4/219 ===
Direct lookahead
An optimal policy:
» The base model:
» The optimal lookahead policy:
» If you can solve this exactly, you do not need any 
tunable parameters!
0
0
max , ( | ) |
T
ttt
t
ECSXS S




  
*
''' 1
'1
( ) arg max ( , ) max ( , ( )) | | ,

 

   t T tt x tt t t t t tt tt X SCSx CSXSSSx
© 2019 W.B. Powell
üïïïïïýïïïïïþ Base model

=== PAGE 5/219 ===
Direct lookahead
The ultimate lookahead policy is optimal
» 2b) Instead, we have to solve an approximation called 
the lookahead model:
» A lookahead policy works by approximating the 
lookahead model.
*
''' 1
'1
( ) arg max ( , ) max ( , ( )) | | ,

 

   t T tt x tt t t t t tt tt X SCSx CSXSSSx
''' ,1
'1
( ) arg max ( , ) max ( , ( )) | | ,
t
tH
DLA
tt x tt tttttttt tt
tt
XS CSx CSXSS Sx





    
© 2019 W.B. Powell

=== PAGE 6/219 ===
Direct lookahead
Direct lookahead policies
» With rare exception, direct lookahead policies are 
trying to solve approximate lookahead models, where 
we might write the policy as
» The challenge is creating a tractable set of 
approximations of the lookahead model.
''' ,1
'1
( ) arg max ( , ) max ( , ( )) | | ,
t
tH
DLA
tt x tt tttttttt ttt
tt
X SCSx CSXSSSx





    
© 2019 W.B. Powell

=== PAGE 7/219 ===
The ultimate lookahead policy is optimal
*
''' 1
'1
( ) arg max ( , ) max ( , ( )) | | ,

 

   t T tt x tt t t t t tt tt X SCSx CSXSSSx
Direct lookahead
© 2019 W.B. Powell

=== PAGE 8/219 ===
Direct lookahead
The lookahead policy
» This can be any of the four classes of policies, but 
optimality is less important, and simplicity is more 
important.
Some options:
» Parameterized policy
• E.g. “order up to”, or “sell when price goes above some point”
• VFA-based policy – We could solve a lookahead DP (exact or 
with ADP)
• Deterministic lookahead
• Stochastic lookahead
– Monte Carlo tree search
© 2019 W.B. Powell

=== PAGE 9/219 ===
Direct lookahead
We can use this notation to create a policy based 
on our lookahead model:
» Simplest lookahead is deterministic.
*
''' ,1
'1
( ) arg max ( , ) max ( , ( )) | | ,





       tH t t t t tt tt tt t t t t tt X SCSx CSXSSSx
Restricted/simplified set of policies
Simplified/discretized set of state variables
Simplified/discretized set of state variables
Sampled set of realizations (or deterministic);
Aggregated staging of decisions and information
Limited horizon
© 2019 W.B. Powell

=== PAGE 10/219 ===
Direct lookahead
Planning your next chess move:
» You put your finger on the piece while you think about 
moves into the future.  This is a lookahead policy, 
illustrated for a problem with discrete actions.
© 2019 W.B. Powell

=== PAGE 11/219 ===
Direct lookahead
Decision trees:
© 2019 W.B. Powell

=== PAGE 12/219 ===
Direct lookahead
Lookahead models use five classes of 
approximations:
» Horizon truncation – Replacing a longer horizon problem 
with a shorter horizon
» Stage aggregation – Replacing multistage problems with 
two-stage approximation.
» Outcome aggregation/sampling – Simplifying the 
exogenous information process
» Discretization – Of time, states and decisions
» Dimensionality reduction – We may ignore some variables 
(such as forecasts) in the lookahead model that we capture 
in the base model (these become latent variables in the 
lookahead model).
© 2019 W.B. Powell

=== PAGE 13/219 ===
Direct lookahead
Lookahead policies are the trickiest to model:
» We create “tilde variables
