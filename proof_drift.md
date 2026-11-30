# Optimal renewal resetting under constant drift — proof companion

Jingkun Zhang (张景焜), Independent Researcher, ORCID [0009-0002-5055-2527](https://orcid.org/0009-0002-5055-2527). Astra/Codex supplied candidate results and kernel strategies; ChatGPT contributed mathematical rederivation, equality and uniqueness arguments, quantitative bounds, computational verification and manuscript preparation. Public research note v0.1, not peer reviewed; global novelty is not certified.

## Theorem
Let X_t=vt+sqrt(2D)W_t, D>0, v real. A target x>0 is sampled once with density beta exp(-beta x), beta>0, and remains fixed. Each attempt starts at zero, uses independent Brownian increments and an iid clock T in (0,infinity], independent of target and motion. Reset instantaneously to zero if the finite clock expires before hitting. Infinite clock allowed. Let J be expected hitting time averaged over the target, with infinity allowed.
- v<=-D beta: every admissible clock has J=infinity.
- -D beta<v<D beta: unique minimizing clock law Exp(r*), r*=(D^2 beta^2-v^2)/(4D), and J*=4D/(D beta+v)^2.
- v>=D beta: unique minimizing law T=infinity a.s., and J*=1/(beta v).
No assertion about feedback, target-aware, non-iid, correlated or costly-reset policies. Uniqueness is of probability law, not a random-number implementation.

## 1. Extended renewal identity
H_x is the free first passage time. For finite t let p_t(x)=P(H_x<=t), b_t(x)=E[min(H_x,t)]. For general T, p(x)=P(H_x<infinity,H_x<=T), b(x)=E[min(H_x,T)]. H_x has continuous finite-time density, so strict versus non-strict at finite clock atoms is immaterial. For every x>0, p(x)>0 since T>0 a.s. and each positive horizon has positive hitting probability. Conditional on fixed x, attempts are iid. The expectation of duration of attempt j times the indicator of reaching it is (1-p)^(j-1)b by independence, including b=infinity. Tonelli sums to b/p. If an attempt never ends, duration and total search time are infinity, so no missing time is hidden by the geometric series. Thus J=integral beta exp(-beta x)b(x)/p(x) dx.

## 2. Positive symmetric kernel for all drift signs
Write h=v/D, m(dx)=exp(-hx)dx and q(x)=beta exp(-(beta-h)x), so actual target density is q dm. Relative distance generator is L=D d^2/dx^2-v d/dx with absorbing zero. For fixed finite t, survival S(x,u)=P(H_x>u) solves the backward heat equation with boundary zero and initial value one for x>0. Integrating in u gives L b_t=-p_t and b_t(0)=0. Classical interior regularity follows also from the reflection formula. Set F(x)=exp(-hx)b_t'(x). Then F'=-D^(-1)exp(-hx)p_t(x)<=0. Monotone first passage in x on a common path implies b_t nondecreasing, hence F>=0. Also b_t approaches t from below. To prove lim F=0, suppose limit c>0. For h>=0, b_t'=exp(hx)F implies unbounded b_t. For h<0, t-b_t(x)>=c exp(hx)/(-h). But t-b_t<=t P(H_x<=t), and for x>max(v,0)t the Brownian reflection bound gives P(H_x<=t)<=2 exp(-(x-max(v,0)t)^2/(4Dt)), a contradiction as x->infinity. Therefore F(infinity)=0 in all regimes. Integrating F' from x to infinity and then b_t' from 0 to x, using nonnegative Tonelli, proves b_t=Kp_t with symmetric kernel
K(x,y)=D^(-1) integral_0^min(x,y) exp(hz) dz, acting with measure m.
For t=infinity take monotone limits of both p_t and b_t, where p_infty=P(H_x<infinity). Mix over any law T using Tonelli; b=Kp, including infinite values. No assumption of finite mean clock or hitting time. K>0 on (0,infinity)^2.

## 3. Global bound and adverse drift
J=double integral K(x,y)q(x)p(y)/p(x) dm(x)dm(y). Swap x,y and take half the sum, then AM-GM yields
J>=B=double integral K(x,y)sqrt(q(x)q(y))dm(x)dm(y)
= D^(-1) integral_0^infinity exp(hz) [integral_z^infinity sqrt(beta) exp(-(beta+h)y/2)dy]^2 dz.
If beta+h<=0, the inner integral is infinite, so J=infinity for all clocks. Otherwise B=4/[D(beta+h)^2]. When J=B<infinity, AM-GM equality and strict positivity imply p/sqrt(q) constant m-a.e.; p continuous on x>0 by dominated integration of finite-horizon reflection formulas and their infinite-horizon limits; thus equality holds everywhere. Moreover p(0+)=1 by dominated convergence (H_x tends to zero in probability, T>0 a.s.; equivalently fixed t>0 reflection formula). Hence p(x)=exp(-(beta-h)x/2).

## 4. Intermediate region, attainment and uniqueness
For -beta<h<beta, set kappa=(beta-h)/2>0 and r=D kappa^2+v kappa=(D^2 beta^2-v^2)/4>0. The Laplace transform of the first passage density gives p_r(x)=exp(-kappa x). Then b_r=(1-p_r)/r; integrating the renewal quotient yields J_r=kappa/[r(beta-kappa)]=4D/(D beta+v)^2. This saturates B. No competing arbitrary iid clock can improve it.

For uniqueness, write S_T(t)=P(T>t), right continuous for finite t>=0. The finite-time density of H_x is
f_x(t)=x/(sqrt(4 pi D)t^(3/2)) exp(-(x-vt)^2/(4Dt)).
Since finite-time ties have probability zero, p(x)=integral_0^infinity f_x(t)S_T(t)dt. Substitution u=1/(4Dt) gives
sqrt(pi) exp(-vx/(2D)) p(x)/x
= integral_0^infinity exp(-x^2 u) u^(-1/2) exp(-v^2/(16D^2 u)) S_T(1/(4Du)) du.
For two clock laws with identical p on x>0, the right sides are identical Laplace transforms at every positive parameter. Measures are locally finite and finite after any positive exponential tilt, since survival is <=1 and u^(-1/2) integrable near zero. Uniqueness of the Laplace transform (e.g. tilt by exp(-u) then uniqueness for finite measures) implies equality of their densities a.e. The weight is strictly positive for u>0, so survival functions agree a.e. on t>0, and right continuity gives agreement everywhere. Their limits as t->infinity give the same mass at infinity. Thus p uniquely identifies the clock law for all v. In the intermediate region the only optimal law is the stated exponential law. This establishes uniqueness of the optimizing clock law.

## 5. Strong favorable drift including boundary
If h>=beta, q is nondecreasing and p nonincreasing because hitting a farther target before the same clock requires first crossing the nearer target. For x<y set u=p(x)/p(y)>=1. The symmetrized integrand minus the integrand for p=1 has factor
q(x)/u+q(y)u-q(x)-q(y)=(u-1)[q(y)-q(x)/u]>=0.
For u>1 the bracket is strictly positive even when h=beta, since q>0. Therefore J>=integral q(K1)dm. Since h>0, direct integration K1=x/(Dh)=x/v, giving 1/(beta v). Infinite clock achieves p=1 for positive drift and this mean. Equality forces p constant a.e. and hence p=1 by continuity and p(0+)=1. If P(T<infinity)>0 then for every x>0 there is a finite t0 with P(T<=t0)>0 and P(H_x>t0)>0; independence gives p(x)<1. Hence the unique optimal clock law is T=infinity, including v=D beta. At the boundary the two value formulas agree and r* tends to zero. At v=-D beta all clocks diverge; no unique finite optimizer exists.

## 6. Auxiliary observation: every essentially bounded clock has infinite target-averaged mean
For T<=M<infinity a.s., choose a>0 with P(T>=a)>0. For large x, b(x)>=a P(T>=a)P(H_x>=a) is bounded below by a positive constant. Meanwhile p(x)<=P(H_x<=M)<=2 exp(-(x-max(v,0)M)^2/(4DM)) for x large. Consequently q dm times b/p grows super-exponentially and J=infinity for all v. Includes deterministic restart and bounded mixtures; zero-drift sharp-restart divergence already recognized by Evans-Ray. Not a claim of wholly new general mechanism.

## 7. Literature scope and test status
Evans & Ray, PRL 134, 247102 (2025), DOI 10.1103/2wpq-gl2j, arXiv:2410.01941v2: Eq. (4) and accompanying text already give the zero-drift exponential-distance/Poisson result; conclusion explicitly proposes potential extensions. This proof gives constant drift, full iid-clock comparison including infinite atoms, sharp adverse-drift impossibility and uniqueness. Do not claim their broad potential question solved, or zero-drift result new. Ray, Mondal & Reuveni, J Phys A 52, 255002 (2019), DOI 10.1088/1751-8121/ab1fcc, arXiv:1811.08239: fixed target drift-restart transition, different known-distance model. Additional nearby work (Pinsky on spatially varying drift or reset intensity and 2026 finite-domain target-distribution optimization) is not excluded by full-text screening. Bounded searches on public model terms located no identical result; further targeted comparison needed. Numerical checks in [verify_A03_drift.py](verify_A03_drift.py) are independent finite-horizon kernel integrations and exponential-mixture comparisons, not proof. No formal verification or independent human peer review.
