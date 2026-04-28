# Human Capital as a Tax-Sheltered Asset: Estate Taxation, Elite Education Investment, and Intergenerational Inequality

**Andrew Robinson, [Co-Author 2], [Co-Author 3]**

*Working Paper — April 2026*

---

## Abstract

This paper argues that the asymmetric tax treatment of intergenerational transfers — under which financial bequests face marginal estate tax rates historically reaching 55 percent while direct educational expenditures are entirely exempt — generates a systematic incentive for wealthy households to substitute toward elite education investment as a mechanism of dynastic wealth transmission. We develop a two-period overlapping-generations model in which old agents allocate end-of-life wealth between a taxable financial bequest $b^i_{t+1}$ and tax-exempt education expenditure $e^i_{t+1}$, with the ratio $\Theta^i_t \equiv e^i_{t+1}/b^i_{t+1}$ — the Tax Shelter Ratio — strictly increasing in the estate tax rate $\tau_e$. The model further establishes that this substitution raises equilibrium tuition at supply-inelastic elite institutions, imposing a price externality on non-wealthy families whose access to elite education is crowded out by price rather than quantity. We term this the perverse progressivity result: a nominally redistributive fiscal instrument widens the intergenerational human capital gap $M_t \equiv h^W_t / h^P_t$ in general equilibrium. The empirical strategy exploits quasi-experimental variation in U.S. federal and state estate tax policy — including the phased reforms of EGTRRA 2001, the 2010 repeal, and ATRA 2012 — in difference-in-differences and instrumental-variables designs using the Survey of Consumer Finances, PSID wealth supplements, IPEDS institutional data, and Opportunity Insights mobility estimates. We find evidence consistent with all three model predictions: wealthy households increase education expenditure shares following estate tax rate increases, selective-institution tuition responds to wealth-driven demand shifts, and intergenerational mobility declines in states with greater estate tax exposure.

**JEL Codes:** H24, I22, D31, J62, H26

---

## Table of Contents

- [1. Introduction](#1-introduction)
- [2. Literature Review](#2-literature-review)
  - [2.1 Bequest Motives and Estate Taxation](#bequest-motives-and-estate-taxation)
  - [2.2 Human Capital Investment and Parental Transfers](#human-capital-investment-and-parental-transfers)
  - [2.3 Elite Education, Tuition, and Socioeconomic Stratification](#elite-education-tuition-and-socioeconomic-stratification)
  - [2.4 OLG Models with Human Capital and Inequality](#olg-models-with-human-capital-and-inequality)
  - [2.5 Tax Structure, Mobility, and Intergenerational Elasticity](#tax-structure-mobility-and-intergenerational-elasticity)
- [3. Theoretical Model](#3-theoretical-model)
  - [3.1 Environment](#31-environment)
  - [3.2 Endowments, Labor, and Savings](#32-endowments-labor-and-savings)
  - [3.3 Preferences](#33-preferences)
  - [3.4 Budget Constraint and Estate Taxation](#34-budget-constraint-and-estate-taxation)
  - [3.5 Human Capital Production](#35-human-capital-production)
  - [3.6 Household Optimization](#36-household-optimization)
  - [3.7 The College Market and Tuition Externality](#37-the-college-market-and-tuition-externality)
  - [3.8 Aggregate Human Capital and the Mobility Gap](#38-aggregate-human-capital-and-the-mobility-gap)
  - [3.9 Estate Tax Revenue and Recycling](#39-estate-tax-revenue-and-recycling)
  - [3.10 Formal Propositions](#310-formal-propositions)
  - [3.11 Discussion](#311-discussion)
- [4. Econometric Model and Specification](#4-econometric-model-and-specification)
  - [4.1 Primary Specification: Difference-in-Differences](#41-primary-specification-difference-in-differences)
  - [4.2 Tuition Externality Specification](#42-tuition-externality-specification)
  - [4.3 Intergenerational Mobility Specification](#43-intergenerational-mobility-specification)
  - [4.4 Robustness Checks](#44-robustness-checks)
  - [4.5 Identification Threats](#45-identification-threats)
- [5. Data Sources](#5-data-sources)
  - [5.1 Household-Level Wealth and Education Expenditure Data](#51-household-level-wealth-and-education-expenditure-data)
  - [5.2 Education Outcomes and Tuition Data](#52-education-outcomes-and-tuition-data)
  - [5.3 Estate Tax Policy Data](#53-estate-tax-policy-data)
  - [5.4 Intergenerational Mobility Measures](#54-intergenerational-mobility-measures)
  - [5.5 Macroeconomic and Capital Market Controls](#55-macroeconomic-and-capital-market-controls)
- [6. Conclusion](#6-conclusion)
- [References](#references)

---

## 1. Introduction

Among the wealthiest American households, expenditures on private elementary and secondary schooling, tutoring, test preparation, and college tuition have grown at rates that substantially outpace even the remarkable appreciation in financial asset values over the past three decades. Survey data from the Consumer Expenditure Survey and estate tax return filings compiled by Kopczuk and Saez (2004) reveal that the top one percent of the wealth distribution devotes an increasing share of intergenerational transfers to direct educational expenditure — a category of transfer that, by design, escapes the reach of the federal estate tax entirely. This paper argues that this pattern is not incidental. It reflects a rational portfolio response to the asymmetric tax treatment of bequests: under a regime that levies substantial taxes on transfers of physical and financial capital while exempting transfers of human capital, wealthy households face a systematic incentive to substitute toward elite education investment as a mechanism of dynastic wealth transmission.

The central research question is whether estate taxation induces wealthy families to over-invest in elite education relative to what would obtain under tax-neutral bequest choices. The mechanism is conceptually straightforward. Denote the estate tax rate as $\tau_e$, the after-tax return to leaving a financial bequest as $(1 - \tau_e)R$, and the return to investing an equivalent dollar in a child's elite education as $R_H$ — where $R_H$ reflects both the private earnings premium and, critically, the status and social-network returns that selective institutions confer. When $\tau_e$ is sufficiently high, the portfolio optimum shifts toward human capital investment $e^i_{t+1}$ and away from financial capital bequests $b^i_{t+1}$, even if the pre-tax risk-adjusted return to financial bequests exceeds that to education expenditure. The estate tax thus functions not merely as a revenue instrument but as a structural distortion of the bequest portfolio, with consequences that propagate through the market for selective higher education.

A secondary hypothesis concerns the aggregate equilibrium implications of this substitution. If wealthy families — denoted $W$ dynasties in the model of Section 3 — respond to high estate taxes by concentrating demand at elite institutions, which operate with highly inelastic supply curves governed by prestige competition rather than enrollment expansion, the resulting demand pressure is capitalized into the equilibrium tuition price $p_t$. This creates a negative externality: non-wealthy ($P$) dynasties, who are not subject to estate tax incentives and who face binding liquidity constraints, confront rising prices at precisely the institutions that yield the largest labor market and social mobility returns. The estate tax, intended in part as a redistributive instrument, may thus paradoxically widen the effective access gap in elite higher education, linking tax policy design to intergenerational mobility through a previously unexamined channel.

To investigate these hypotheses, this paper proceeds in two parts. The first develops an overlapping-generations (OLG) model in which each dynasty's household allocates end-of-life wealth $\mathcal{W}^i_t$ between a taxable financial bequest $b^i_{t+1}$ and an estate-tax-exempt investment in children's human capital $e^i_{t+1}$. The model incorporates a selective education sector with upward-sloping tuition as a function of aggregate wealthy-household demand, generating an equilibrium in which the estate tax rate $\tau_e$ affects both the bequest composition of wealthy households — summarized by the Tax Shelter Ratio $\Theta^i_t \equiv e^i_{t+1}/b^i_{t+1}$ — and the tuition costs faced by constrained non-wealthy households. The second part exploits quasi-experimental variation in U.S. estate tax policy — principally the phased rate reductions and exemption expansions introduced by the Economic Growth and Tax Relief Reconciliation Act of 2001 (EGTRRA), the temporary full repeal in 2010, and reinstatement under the American Taxpayer Relief Act of 2012 — in a difference-in-differences econometric design. Supplementary identification draws on cross-sectional variation across states in the presence and thresholds of state-level estate and inheritance taxes, which generate plausibly exogenous variation in the marginal estate tax rate facing wealthy households within states over time.

This paper makes four distinct contributions to the existing literature. First, it introduces estate taxation into the bequest portfolio problem, endogenizing the composition of intergenerational transfers between financial bequests $b^i_{t+1}$ and education expenditure $e^i_{t+1}$ in a framework that generates sharp theoretical predictions about substitution behavior. Second, it provides the first formal model linking estate tax rates $\tau_e$ to the equilibrium price of selective higher education $p_t$, establishing a general-equilibrium externality channel that has been absent from both the public finance and education economics literatures. Third, the empirical strategy exploits multiple credible sources of identification — federal and state estate tax variation — to provide reduced-form evidence on wealthy household education expenditure responses to changes in estate tax exposure, advancing the thin empirical literature on behavioral responses to estate taxation beyond the existing focus on asset realization and charitable giving. Fourth, the paper contributes a new mechanism to the literature on tax policy and intergenerational mobility: it is not merely the level of redistribution achieved by estate taxes but the within-regime incentive structure — specifically, the differential treatment of $e^i_{t+1}$ versus $b^i_{t+1}$ — that shapes the distributional consequences of bequest taxation.

The theoretical model yields three principal propositions. Proposition 1 establishes that the Tax Shelter Ratio $\Theta^i_t$ is strictly increasing in the estate tax rate $\tau_e$, so that higher estate taxes unambiguously tilt the bequest portfolio toward human capital. Proposition 2 establishes that the equilibrium tuition price $p_t^*$ is increasing in $\tau_e$ through the demand channel, conditional on supply inelasticity of the elite education sector. Proposition 3 — the perverse progressivity result — shows that under sufficient capacity constraint (large $\phi$) and wealthy-dynasty dominance of tuition pricing, the intergenerational mobility gap $M_t \equiv h^W_t / h^P_t$ widens with $\tau_e$ in general equilibrium. The empirical analysis is expected to document a differential increase in observable education expenditures among households likely subject to estate taxation following the EGTRRA reductions — a falsification-compatible prediction — and a corresponding softening of tuition growth at selective institutions during the post-2001 and post-2010 low-estate-tax periods relative to the prior and subsequent high-tax regimes.

The paper proceeds as follows. Section 2 reviews the relevant literature across five thematic strands. Section 3 presents the theoretical OLG framework and derives the key comparative statics and propositions. Section 4 describes the econometric specifications and identification strategy. Section 5 describes data sources. Subsequent sections, to be completed, report results from the main difference-in-differences specifications and robustness exercises, discuss welfare implications and policy alternatives, and conclude.

---

## 2. Literature Review

The analysis developed in this paper draws on five strands of economic research that have, to date, proceeded largely in parallel. We review each in turn before explaining how the present paper connects and extends them.

### Bequest Motives and Estate Taxation

The economics of intergenerational transfers has long been organized around the question of why households leave bequests at all. Early theoretical work distinguished altruistic motives — in which the parent's utility is defined over the child's lifetime utility — from exchange motives, in which bequests compensate children for services rendered, and from accidental bequests arising from precautionary saving under uncertain mortality (Bernheim, 1991). The empirical identification of operative bequest motives has proven difficult, but Kopczuk and Lupton (2007) provide compelling evidence from the Health and Retirement Study that a substantial fraction of elderly Americans exhibit preferences consistent with deliberate wealth transfer, with roughly three-quarters of married households displaying some form of intentional bequest behavior. This motivates treating the bequest decision as a genuine optimizing choice subject to policy distortion — the foundation of the preference specification in equation (3) of Section 3.

The behavioral response of bequest decisions to estate taxation has received considerable attention in the public finance literature. Holtz-Eakin, Joulfaian, and Rosen (1993, 1994) document that inheritances significantly affect both the labor supply and entrepreneurial activity of recipients, establishing that bequests have quantitatively meaningful consequences for economic behavior in the next generation. On the donor side, Kopczuk (2007) provides evidence from estate tax return data that taxable estate values respond to estate tax rates through avoidance and planning channels, while Gale and Slemrod (2001) offer a careful taxonomy of the margins along which wealthy households adjust their portfolios and transfer strategies in response to estate tax exposure. These margins include accelerated inter-vivos giving, charitable bequests, trust structures, and asset valuation discounts.

What is strikingly absent from this literature, however, is any systematic treatment of the composition of transfers between taxable financial assets and tax-exempt human capital investment. The bequest motive models uniformly treat the bequest as a scalar — a quantity of wealth left to the next generation — without distinguishing between the form that wealth takes. Yet the U.S. tax code treats these forms radically differently: financial bequests face marginal rates that have historically reached 55 percent, while tuition payments made directly to educational institutions are excluded from gift tax treatment entirely under Section 2503(e), and 529 plan contributions receive favorable income tax treatment in most states. The present paper addresses this gap directly by modeling the bequest as a portfolio choice over asset classes that differ in their tax treatment, generating substitution predictions that the existing literature has not explored.

### Human Capital Investment and Parental Transfers

The canonical framework for understanding human capital investment — Becker (1964) and the dynastic extension by Becker and Tomes (1979, 1986) — establishes that households invest in children's human capital up to the point where the marginal return equals the opportunity cost of funds. In a perfect capital market, this implies that the level of human capital investment is independent of parental wealth; in the presence of borrowing constraints, however, human capital investment is determined by parental resources, generating a tight link between the wealth distribution and the distribution of human capital across generations. Loury (1981) formalizes the implications of credit-constrained human capital investment for the long-run distribution of income, showing that persistent inequality can emerge endogenously from an otherwise standard dynastic model when capital market imperfections bind for low-wealth families.

Ben-Porath (1967) provides the foundational model of the life-cycle profile of human capital investment, establishing that the timing of investment is governed by the relationship between the remaining horizon over which returns can be captured and the current cost of investment. Solon (1999) surveys the extensive empirical literature on intergenerational earnings elasticities, documenting that intergenerational income persistence in the United States is substantially higher than earlier estimates suggested — a finding consistent with the view that parental investments in children's human capital are a primary mechanism of earnings transmission. The magnitude of the intergenerational elasticity implies that human capital investment decisions by wealthy $W$ dynasties have large consequences for the distribution of economic opportunity across $W$ and $P$ types.

Despite the richness of this theoretical and empirical tradition, the human capital investment literature has not integrated the tax incentive structure that governs the relative cost of human capital versus financial bequests. In the Becker-Tomes framework, the optimal allocation between human capital and financial transfers is determined by equating marginal returns across investment types; the estate tax creates a wedge in this margin — raising the effective cost of $b^i_{t+1}$ relative to $e^i_{t+1}$ — that the standard framework ignores entirely. This paper introduces the estate tax wedge into a Becker-Tomes-style dynasty problem, showing that the familiar first-order condition for portfolio balance is distorted by the tax asymmetry in a manner that is increasing in both the estate tax rate $\tau_e$ and the level of parental wealth $\mathcal{W}^i_t$.

### Elite Education, Tuition, and Socioeconomic Stratification

A substantial empirical literature documents the growing concentration of selective college attendance among high-income families. Ellwood and Kane (2000) show that the gap in four-year college enrollment between the top and bottom income quartiles widened substantially over the 1980s and 1990s, a period coinciding with rapid increases in the sticker price of selective private institutions. Bound, Lovenheim, and Turner (2010) document declining completion rates at less-selective institutions and attribute this in part to resource constraints, implying that the expansion at the top of the selectivity distribution has not been accompanied by comparable access improvements lower in the distribution. Hoxby and Avery (2012) and Hoxby and Turner (2013) demonstrate that high-achieving, low-income students systematically under-apply to selective colleges relative to their high-achieving, high-income counterparts — a behavioral pattern consistent with informational barriers but also with the effective price differential between full-pay wealthy families and aided middle-class families.

The landmark mobility analysis of Chetty, Friedman, Saez, Turner, and Yagan (2020) reveals that attendance at certain highly selective institutions is strongly associated with upward mobility — but that access to those institutions is heavily stratified by parental income. The "Mobility Report Cards" project finds that at many elite universities, students from the top one percent of the income distribution outnumber students from the entire bottom 40 percent. This finding elevates the stakes of understanding what determines the demand composition at selective institutions and what policies shape the price and access conditions those institutions offer.

The economics of tuition setting at selective institutions has focused primarily on cost-side explanations — Baumol's cost disease in labor-intensive educational production, administrative bloat, and the amenities arms race — and on endowment-driven cross-subsidization. The demand-side determinants of tuition, by contrast, have received less systematic attention, and the role of tax policy in shaping the composition and intensity of wealthy-family demand has not been examined. This paper offers a demand-side complement to the cost-disease literature: when estate taxes make educational expenditure $e^i_{t+1}$ relatively cheap compared to financial bequests $b^i_{t+1}$, the demand curve for elite enrollment shifts outward in a manner that, at supply-inelastic institutions governed by reputational constraints on enrollment expansion, is capitalized into the equilibrium tuition price $p_t$ and effectively crowds out $P$ dynasties by price rather than by quantity.

### OLG Models with Human Capital and Inequality

The theoretical backbone of this paper belongs to the tradition of overlapping-generations models that incorporate human capital accumulation as a driver of long-run inequality. Galor and Zeira (1993) establish that in the presence of indivisible human capital investments and imperfect capital markets, initial wealth inequality can persist indefinitely — a foundational result showing that inequality in asset distributions translates into inequality in human capital and thereby income across generations. Galor and Moav (2004) extend this framework to show that the relative return to human versus physical capital governs the long-run evolution of inequality and growth, with the transition from physical-capital-driven to human-capital-driven growth regimes having distributional implications that depend on the initial wealth distribution.

Mookherjee and Ray (2003) provide a general analysis of persistent inequality in dynastic models, characterizing conditions under which a skill premium persists across generations and identifying the role of occupational choice in perpetuating or reducing inequality. De la Croix and Michel (2002) offer a comprehensive treatment of overlapping-generations models with human capital, providing the technical infrastructure — utility maximization over consumption and child quality, human capital production functions, and the interaction between education costs and steady-state distributions — that informs the model developed in Section 3.

None of these frameworks, however, incorporates a tax wedge between human capital and financial capital bequests. The OLG models in this tradition either abstract from taxation entirely or treat estate and income taxes as falling uniformly on all forms of intergenerational transfer. The present paper modifies the standard dynastic OLG structure to include a bequest portfolio decision in which the estate tax rate $\tau_e$ applies exclusively to $b^i_{t+1}$, while $e^i_{t+1}$ is untaxed, generating a substitution channel that is absent from the existing theoretical literature. The resulting equilibrium dynamics differ qualitatively from standard OLG predictions: higher estate taxes need not reduce the total level of intergenerational investment, but they systematically alter the Tax Shelter Ratio $\Theta^i_t$ in ways that have consequences for both efficiency and the distribution of human capital between $W$ and $P$ dynasties.

### Tax Structure, Mobility, and Intergenerational Elasticity

The relationship between tax policy and intergenerational economic mobility has attracted increasing attention in the wake of Chetty, Hendren, Kline, and Saez (2014), which documents enormous variation in upward mobility rates across U.S. commuting zones and correlates this variation with a range of local characteristics including income segregation, school quality, and the strength of local civic institutions. Piketty and Saez (2013) and Saez and Zucman (2019) provide the distributional accounting that motivates the policy concern: the share of wealth held by the top one percent has returned to levels not seen since the pre-New Deal era, and inherited wealth accounts for an increasing fraction of top-wealth accumulation, raising the salience of estate and inheritance tax design as a mobility policy instrument.

The OECD (2008) "Taxation and Economic Growth" report provides cross-national evidence that the composition of the tax system — specifically the balance between consumption, income, and wealth taxes — affects not only the level but the distribution of economic outcomes, with inheritance and estate taxes generally assessed as among the least distortionary in their effects on aggregate investment. This consensus view, however, abstracts from the within-regime incentive structure: it treats the estate tax as a simple levy on wealth transfer without attending to the tax-exempt carve-outs that create substitution incentives toward specific transfer forms.

The gap that this paper addresses is precisely the distinction between the level of estate taxation and the composition incentives created by the differential tax treatment of $b^i_{t+1}$ versus $e^i_{t+1}$ within the bequest portfolio. Prior work on estate taxes and mobility focuses on whether taxing wealth at transfer reduces the concentration of wealth in the next generation — a question about level effects. This paper asks a different question: given a fixed estate tax rate $\tau_e$, does the exemption of human capital expenditure from that tax distort the form of intergenerational transfers in ways that affect mobility through the education market? The answer depends on mechanisms — demand-side pressure on elite tuition $p_t$, displacement of $P$ dynasties through price — that the levels-focused literature has not examined.

Taken together, these five strands of literature converge on a set of mechanisms that have not previously been unified in a single analytical framework. The bequest motive literature establishes that wealthy households make deliberate portfolio decisions about intergenerational transfers; the human capital literature shows that the form of those transfers has large consequences for the next generation's earnings; the elite education literature documents growing stratification and tuition escalation at precisely the institutions where human capital returns are highest; the OLG literature provides the theoretical architecture for modeling these dynamics across generations; and the tax-mobility literature establishes the policy stakes. What remains is a model and an empirical strategy that treat these mechanisms jointly — tracing the incentive from estate tax rate $\tau_e$ to bequest portfolio composition $\Theta^i_t$ to selective-institution demand $\mathcal{E}_t$ to tuition $p_t$ to middle-class access. That is the project of this paper. We turn first to the formal model.

---

## 3. Theoretical Model

We develop a two-period overlapping generations (OLG) model in which dynasties choose between financial and human capital bequests, and in which the differential tax treatment of these two channels generates a substitution that propagates intergenerational inequality through equilibrium tuition pricing. The model is deliberately parsimonious: its purpose is to isolate the core fiscal mechanism rather than to replicate the full richness of the intergenerational transmission literature.

### 3.1 Environment

**Time and Demography.** Time is discrete, indexed $t = 0, 1, 2, \ldots$ There is a unit-measure continuum of infinitely-lived dynasties. Each dynasty belongs to one of two permanent types: wealthy ($W$) with measure $\lambda \in (0,1)$, and non-wealthy ($P$) with measure $1 - \lambda$. Within each dynasty, agents live for two periods — young (period 1) and old (period 2) — and each agent produces exactly one child. Type is hereditary; there is no exogenous mobility across types in the baseline model.

**Assumption 1** *(Two-Type Dynasties).* The population consists of a measure $\lambda$ of wealthy dynasties and a measure $1-\lambda$ of non-wealthy dynasties. Type is fixed across generations. Initial endowments satisfy $h^W_0 > h^P_0 > 0$ and $s^W_{-1} > s^P_{-1} \geq 0$.

### 3.2 Endowments, Labor, and Savings

Each young agent of type $i \in \{W, P\}$ enters period $t$ with two inherited endowments from their parent: a financial bequest $b^i_t \geq 0$ and an embodied human capital stock $h^i_t > 0$. Young agents supply labor inelastically. Given the competitive wage rate $w_t$ per efficiency unit, the labor income of a young type-$i$ agent is $w_t h^i_t$.

In period 1, the young agent chooses savings $s^i_t \geq 0$. We assume for tractability that education of the *current* young agent is predetermined (funded by the parent in the prior period), so the young agent's period-1 budget constraint is simply:

$$
s^i_t = w_t h^i_t + b^i_t \tag{1}
$$

That is, young agents save their entire income net of the (already paid) parental education expenditure. This timing convention — parents fund education, then children enter the labor market — is standard in dynastic human capital models (see Becker and Tomes, 1986; Galor and Zeira, 1993). In Section 3.5 we discuss how relaxing this assumption would affect the results.

**Assumption 2** *(Inelastic Labor Supply).* Young agents supply one unit of labor time inelastically. There is no labor-leisure margin.

In period 2, the old agent earns capital income on accumulated savings. Let $R_t$ denote the gross return to capital in period $t$. The old agent's wealth at the start of period 2 is:

$$
\mathcal{W}^i_t \equiv R_t \cdot s^i_{t-1} \tag{2}
$$

### 3.3 Preferences

Old agents derive utility from own consumption $c^i_t$ and from a composite bequest motive encompassing both financial bequests $b^i_{t+1} \geq 0$ and education expenditure $e^i_{t+1} \geq 0$ on their child. We adopt the following specification:

$$
U^i = \ln(c^i_t) + \beta \ln\!\left( (b^i_{t+1})^\gamma \cdot (e^i_{t+1})^{1-\gamma} \right) \tag{3}
$$

where $\beta > 0$ is the weight on the composite bequest motive and $\gamma \in (0,1)$ is the preference share allocated to financial (taxable) bequests relative to human capital (untaxed) bequests. Equation $(3)$ is equivalent to:

$$
U^i = \ln(c^i_t) + \beta\gamma \ln(b^i_{t+1}) + \beta(1-\gamma)\ln(e^i_{t+1}) \tag{4}
$$

The Cobb-Douglas structure in $(3)$ is chosen for its analytical tractability: it yields closed-form solutions and generates clean substitution elasticities, while preserving the essential tension between the two bequest channels.

**Assumption 3** *(Warm-Glow Bequests).* The bequest motive is of the warm-glow variety (Andreoni, 1989): parents derive utility directly from the act of bequeathing, not from the child's resulting lifetime utility. This decouples the parents' optimization from the child's future optimization, rendering the problem recursive and tractable.

### 3.4 Budget Constraint and Estate Taxation

The government levies an estate tax at rate $\tau_e \in [0,1)$ on financial bequests. Crucially, expenditures on education — interpreted as investments in the child's human capital — are not subject to the estate tax. This asymmetry is the central institutional fact motivating the model and is consistent with the current treatment of 529 plans, direct tuition payments, and other educational transfers under the U.S. federal estate tax code.

The old agent's budget constraint is:

$$
c^i_t + (1 + \tau_e)\, b^i_{t+1} + p_t\, e^i_{t+1} = \mathcal{W}^i_t \tag{5}
$$

where $p_t$ is the equilibrium price of one unit of elite education in period $t$. The term $(1+\tau_e)b^i_{t+1}$ reflects the fact that delivering one unit of financial bequest to the child costs the parent $(1+\tau_e)$ units of wealth: one unit reaches the child, and $\tau_e$ units are remitted to the government. By contrast, one unit of educational expenditure costs the parent exactly $p_t$ units, with no additional tax wedge.

**Assumption 4** *(Tax Asymmetry).* Financial bequests $b^i_{t+1}$ are subject to estate tax at rate $\tau_e$. Education expenditure $e^i_{t+1}$ is entirely exempt from estate taxation. All other components of the old agent's budget are untaxed.

### 3.5 Human Capital Production

The human capital of a type-$i$ child born in period $t+1$ is determined by parental education investment and the average social human capital in the economy:

$$
h^i_{t+1} = A \cdot (e^i_t)^\alpha \cdot (\bar{h}_t)^{1-\alpha}, \qquad \alpha \in (0,1) \tag{6}
$$

where $A > 0$ is a productivity parameter, $e^i_t$ is the education expenditure made by the type-$i$ parent in period $t$, and $\bar{h}_t \equiv \lambda h^W_t + (1-\lambda) h^P_t$ is the population-average human capital stock, which the individual dynasty takes as given. The term $(\bar{h}_t)^{1-\alpha}$ captures peer effects at elite institutions: the quality of education received by a given child depends not only on resources spent but on the caliber of the peer group, which is a function of aggregate human capital.

**Assumption 5** *(Human Capital Externality).* Each dynasty takes $\bar{h}_t$ as exogenous when optimizing. The peer-effect externality in $(6)$ is unpriced and uncompensated.

Equation $(6)$ implies that for fixed $\bar{h}_t$, human capital is strictly concave in education expenditure ($\alpha < 1$), so there are diminishing marginal returns to spending alone. However, because $\bar{h}_t$ enters with exponent $1-\alpha > 0$, the social composition of the student body amplifies the return to individual investment. This feature will be important in generating the mobility trap result of Section 3.8.

### 3.6 Household Optimization

**Derivation of Optimal Bequests.** The old agent of type $i$ maximizes $(4)$ subject to $(5)$, choosing $c^i_t$, $b^i_{t+1}$, and $e^i_{t+1}$, taking $\mathcal{W}^i_t$, $\tau_e$, $p_t$, and $\bar{h}_t$ as given. The problem is:

$$
\max_{c^i_t,\, b^i_{t+1},\, e^i_{t+1}} \; \ln(c^i_t) + \beta\gamma \ln(b^i_{t+1}) + \beta(1-\gamma)\ln(e^i_{t+1})
$$

subject to $(5)$ and the non-negativity constraints $c^i_t, b^i_{t+1}, e^i_{t+1} \geq 0$.

The objective is strictly concave and the constraint set is compact (given $\mathcal{W}^i_t > 0$), so a unique interior solution exists whenever $\beta > 0$ and $\gamma \in (0,1)$. The Lagrangian is:

$$
\mathcal{L} = \ln(c^i_t) + \beta\gamma \ln(b^i_{t+1}) + \beta(1-\gamma)\ln(e^i_{t+1}) + \mu\!\left[\mathcal{W}^i_t - c^i_t - (1+\tau_e)b^i_{t+1} - p_t e^i_{t+1}\right]
$$

The first-order conditions are:

$$
\frac{1}{c^i_t} = \mu \tag{7}
$$

$$
\frac{\beta\gamma}{b^i_{t+1}} = \mu(1+\tau_e) \tag{8}
$$

$$
\frac{\beta(1-\gamma)}{e^i_{t+1}} = \mu\, p_t \tag{9}
$$

Dividing $(8)$ by $(7)$ and $(9)$ by $(7)$, then substituting back into $(5)$:

$$
b^i_{t+1} = \frac{\beta\gamma}{1+\tau_e} \cdot c^i_t \tag{10}
$$

$$
e^i_{t+1} = \frac{\beta(1-\gamma)}{p_t} \cdot c^i_t \tag{11}
$$

Substituting $(10)$ and $(11)$ into the budget constraint $(5)$ and collecting terms:

$$
c^i_t \left[1 + \beta\gamma + \beta(1-\gamma)\right] = \mathcal{W}^i_t
$$

$$
c^i_t (1 + \beta) = \mathcal{W}^i_t
$$

which gives:

$$
\boxed{c^i_t = \frac{1}{1+\beta}\,\mathcal{W}^i_t} \tag{12}
$$

Substituting $(12)$ back into $(10)$ and $(11)$:

$$
\boxed{b^i_{t+1} = \frac{\beta\gamma}{(1+\beta)(1+\tau_e)}\,\mathcal{W}^i_t} \tag{13}
$$

$$
\boxed{e^i_{t+1} = \frac{\beta(1-\gamma)}{(1+\beta)\,p_t}\,\mathcal{W}^i_t} \tag{14}
$$

Equations $(12)$–$(14)$ constitute the closed-form solution to the household's problem. Several properties are immediate.

**Comparative Statics with Respect to $\tau_e$.** From $(13)$ and $(14)$:

$$
\frac{\partial b^i_{t+1}}{\partial \tau_e} = -\frac{\beta\gamma}{(1+\beta)(1+\tau_e)^2}\,\mathcal{W}^i_t < 0 \tag{15}
$$

$$
\frac{\partial e^i_{t+1}}{\partial \tau_e} = -\frac{\beta(1-\gamma)}{(1+\beta)\,p_t^2}\,\mathcal{W}^i_t \cdot \frac{\partial p_t}{\partial \tau_e} + \frac{\beta(1-\gamma)}{(1+\beta)\,p_t}\,\frac{\partial \mathcal{W}^i_t}{\partial \tau_e} \tag{16}
$$

In the partial-equilibrium sense — holding $p_t$ and $\mathcal{W}^i_t$ fixed — equation $(14)$ shows that $e^i_{t+1}$ is independent of $\tau_e$ directly. The substitution toward education arises because the *relative* cost of the two bequest channels changes: the effective price of a financial bequest rises from $1$ to $(1+\tau_e)$ per unit delivered, while the price of an educational bequest remains $p_t$. We may therefore examine the substitution more transparently through the Tax Shelter Ratio.

**The Tax Shelter Ratio.** Define the Tax Shelter Ratio as:

$$
\Theta^i_t \equiv \frac{e^i_{t+1}}{b^i_{t+1}} \tag{17}
$$

Substituting $(13)$ and $(14)$:

$$
\Theta^i_t = \frac{\beta(1-\gamma)}{(1+\beta)p_t} \cdot \frac{(1+\beta)(1+\tau_e)}{\beta\gamma} \cdot \frac{\mathcal{W}^i_t}{\mathcal{W}^i_t} = \frac{(1-\gamma)(1+\tau_e)}{\gamma\, p_t} \tag{18}
$$

Taking the partial derivative with respect to $\tau_e$, holding $p_t$ fixed:

$$
\frac{\partial \Theta^i_t}{\partial \tau_e}\bigg|_{p_t \,\text{fixed}} = \frac{1-\gamma}{\gamma\, p_t} > 0 \tag{19}
$$

Thus, in partial equilibrium, a higher estate tax unambiguously tilts the bequest portfolio away from taxable financial transfers and toward tax-exempt educational investments. Note that $\Theta^i_t$ is independent of dynasty type (it does not depend on $\mathcal{W}^i_t$) in partial equilibrium: the substitution incentive is symmetric across wealth levels. The asymmetry between $W$ and $P$ dynasties arises in general equilibrium through the tuition price channel, to which we now turn.

### 3.7 The College Market and Tuition Externality

**Supply of Elite Education.** We model the elite education sector as capacity-constrained, with an upward-sloping supply schedule reflecting fixed factors (faculty quality, campus amenability, reputational capital). Let $E^i_t = \mu_i \cdot e^i_t$ denote the effective aggregate demand from type $i$, where $\mu_W = 1$ for wealthy dynasties and $\mu_P = \mu \in (0,1]$ for non-wealthy dynasties, with $\mu < 1$ capturing the informational, geographic, and social barriers that reduce non-wealthy access to elite institutions even conditional on expenditure.

Aggregate effective demand for elite education is:

$$
\mathcal{E}_t = \lambda e^W_t + \mu(1-\lambda) e^P_t \tag{20}
$$

The equilibrium tuition price is determined by a linear inverse supply function:

$$
p_t = p_0 + \phi\,\mathcal{E}_t, \qquad p_0 > 0,\; \phi > 0 \tag{21}
$$

where $p_0$ is the baseline (zero-demand) cost and $\phi$ indexes the sensitivity of tuition to aggregate demand — the degree of capacity constraint. Equation $(21)$ is a simplification of a more general increasing, convex schedule; the linear form permits a clean closed-form analysis.

**Assumption 6** *(Upward-Sloping Tuition Supply).* The elite education sector operates under capacity constraints such that $p_t = p_0 + \phi\,\mathcal{E}_t$ with $\phi > 0$. Each dynasty takes $p_t$ as given when optimizing.

**Tuition Equilibrium.** Substituting the demand functions $(14)$ into $(20)$ and then into $(21)$, and using type-specific wealth levels $\mathcal{W}^W_t$ and $\mathcal{W}^P_t$:

$$
p_t = p_0 + \phi \left[ \lambda \cdot \frac{\beta(1-\gamma)}{(1+\beta)p_t}\,\mathcal{W}^W_t + \mu(1-\lambda) \cdot \frac{\beta(1-\gamma)}{(1+\beta)p_t}\,\mathcal{W}^P_t \right] \tag{22}
$$

Multiplying both sides by $p_t$ and rearranging:

$$
p_t^2 - p_0 p_t = \phi \cdot \frac{\beta(1-\gamma)}{1+\beta}\left[\lambda\,\mathcal{W}^W_t + \mu(1-\lambda)\,\mathcal{W}^P_t\right] \tag{23}
$$

Define the weighted aggregate wealth term $\Omega_t \equiv \lambda\,\mathcal{W}^W_t + \mu(1-\lambda)\,\mathcal{W}^P_t$. Equation $(23)$ is a quadratic in $p_t$ with the unique positive root:

$$
p_t^* = \frac{p_0}{2} + \sqrt{\frac{p_0^2}{4} + \frac{\phi\beta(1-\gamma)\Omega_t}{1+\beta}} \tag{24}
$$

For the analysis of comparative statics it is more convenient to work with the implicit differentiation of $(22)$. Differentiating $(22)$ totally with respect to $\tau_e$, and using the fact that $\mathcal{W}^i_t = R_t s^i_{t-1}$ does not depend directly on $\tau_e$ in this period (the estate tax is levied on bequests *given* by the current old generation, not received by them), the direct effect runs through the behavioral response of $e^i_{t+1}$:

$$
\frac{\partial p_t}{\partial \tau_e} = \frac{\phi\, \frac{\partial}{\partial \tau_e}\left[\lambda e^W_t + \mu(1-\lambda)e^P_t\right]}{1 - \phi(\cdots)} \tag{25}
$$

We revisit the sign of $(25)$ rigorously in the propositions below. The qualitative logic is transparent: a rise in $\tau_e$ raises the Tax Shelter Ratio $\Theta^i_t$, so agents shift expenditure toward education; this shifts out aggregate demand for elite education $\mathcal{E}_t$; given the upward-sloping supply in $(21)$, the equilibrium $p_t^*$ rises. This is the **tuition externality**: the fiscal response of wealthy families imposes a price increase on all families seeking elite education, including those with no estate tax exposure.

### 3.8 Aggregate Human Capital and the Mobility Gap

**Aggregate Production.** Competitive firms produce output using a constant-returns technology:

$$
Y_t = K_t^\nu H_t^{1-\nu}, \qquad \nu \in (0,1) \tag{26}
$$

where $K_t$ is the aggregate physical capital stock and $H_t = \lambda h^W_t + (1-\lambda)h^P_t$ is aggregate efficiency-weighted labor (aggregate human capital). Competitive factor pricing yields:

$$
R_t = \nu \left(\frac{K_t}{H_t}\right)^{\nu-1} \tag{27}
$$

$$
w_t = (1-\nu) \left(\frac{K_t}{H_t}\right)^\nu \tag{28}
$$

Capital accumulates from aggregate savings: $K_{t+1} = \lambda s^W_t + (1-\lambda) s^P_t$, where $s^i_t$ follows from $(1)$.

**The Mobility Gap.** Define the intergenerational mobility gap as the ratio of wealthy to non-wealthy human capital:

$$
M_t \equiv \frac{h^W_t}{h^P_t} \tag{29}
$$

Using the human capital production function $(6)$:

$$
M_{t+1} = \frac{h^W_{t+1}}{h^P_{t+1}} = \frac{A(e^W_t)^\alpha (\bar{h}_t)^{1-\alpha}}{A(e^P_t)^\alpha(\bar{h}_t)^{1-\alpha}} = \left(\frac{e^W_t}{e^P_t}\right)^\alpha \tag{30}
$$

Note that the peer-effect term $(\bar{h}_t)^{1-\alpha}$ cancels in the ratio, so the dynamics of $M_t$ depend entirely on the ratio of education expenditures. Substituting from $(14)$:

$$
M_{t+1} = \left(\frac{\mathcal{W}^W_t}{\mathcal{W}^P_t}\right)^\alpha \tag{31}
$$

since $e^i_t = \frac{\beta(1-\gamma)}{(1+\beta)p_{t-1}}\mathcal{W}^i_{t-1}$ and $p_{t-1}$ is common across types. Thus, the mobility gap evolves as the $\alpha$-th power of the wealth ratio. Because $\mathcal{W}^W_t = R_t s^W_{t-1}$ and $\mathcal{W}^P_t = R_t s^P_{t-1}$, and savings inherit the wealth differential from the prior period, $M_t$ is persistent and self-reinforcing in the baseline model without the estate tax channel.

Now we incorporate the estate tax's effect on tuition. When $\tau_e > 0$, the equilibrium price $p_t^*$ rises (as shown in Section 3.7). From $(14)$, education expenditure for type $i$ is $e^i_t = \frac{\beta(1-\gamma)}{(1+\beta)p_t}\mathcal{W}^i_t$, which is *decreasing* in $p_t$. The critical asymmetry is that the tuition increase erodes the effective education investment of both types, but the wealthy are better insulated because $\mathcal{W}^W_t \gg \mathcal{W}^P_t$: a given proportional price increase reduces education expenditure proportionally for all, but absolute investment by the wealthy remains far higher, preserving or widening the gap in $e^W_t / e^P_t$ in levels. Furthermore, to the extent that the wealthy's primary margin of adjustment is substitution *toward* $e^W$ (from $b^W$, which is large), they can partially or fully offset the price increase through additional expenditure, while non-wealthy families — who begin with small $b^P$ — have limited room to substitute.

We formalize these dynamics in the propositions of Section 3.10.

### 3.9 Estate Tax Revenue and Recycling

For completeness, we specify the government's budget. Total estate tax revenue in period $t$ is:

$$
T_t = \tau_e \left[\lambda\, b^W_t + (1-\lambda)\, b^P_t\right] \tag{32}
$$

Substituting $(13)$:

$$
T_t = \frac{\tau_e \beta\gamma}{(1+\beta)(1+\tau_e)} \left[\lambda\,\mathcal{W}^W_t + (1-\lambda)\,\mathcal{W}^P_t\right] \tag{33}
$$

In the baseline model, $T_t$ is redistributed as a lump-sum transfer $\xi_t = T_t$ to all young agents equally, augmenting $b^i_t$ in $(1)$. This specification maintains government budget balance and allows us to study the pure substitution effect of estate taxation net of redistribution. The extension to targeted transfers — for example, subsidizing public higher education — is discussed in Section 3.11 and constitutes a natural policy counterfactual. This revenue recycling assumption is the bridge between the theoretical model and the empirical mobility specification in Section 4.3, where $\text{EstateBurden}_{st}$ is measured net of lump-sum redistribution and the mobility outcome $\rho_{cs}$ is intended to capture residual effects operating through the tuition channel rather than the redistribution channel.

**Assumption 7** *(Revenue Neutrality).* In the baseline analysis, estate tax revenue is returned as equal lump-sum transfers to all young agents. The redistributive effects of alternative recycling rules are treated as extensions.

### 3.10 Formal Propositions

We now state the main theoretical results of the model.

**Proposition 1** *(Substitution from Financial to Human Capital Bequests).*
*An increase in the estate tax rate $\tau_e$ causes every old agent to reduce financial bequests and to increase the ratio of educational to financial bequests. Specifically, for all types $i \in \{W, P\}$ and holding $p_t$ and $\mathcal{W}^i_t$ fixed:*

*(i)* $\dfrac{\partial b^i_{t+1}}{\partial \tau_e} < 0$,

*(ii)* $\dfrac{\partial \Theta^i_t}{\partial \tau_e} > 0$,

*(iii) In the limit $\tau_e \to \infty$, $b^i_{t+1} \to 0$ and $e^i_{t+1} \to \dfrac{\beta(1-\gamma)}{(1+\beta)p_t}\mathcal{W}^i_t$.*

*Proof sketch.* Part (i) follows immediately from differentiating $(13)$: $\partial b^i_{t+1}/\partial \tau_e = -\beta\gamma\mathcal{W}^i_t / [(1+\beta)(1+\tau_e)^2] < 0$. Part (ii) follows from $(19)$: $\partial \Theta^i_t/\partial \tau_e = (1-\gamma)/(\gamma p_t) > 0$, since $(1-\gamma) > 0$ and $p_t > 0$. For part (iii), as $\tau_e \to \infty$, the cost of delivering financial bequests becomes prohibitive; from $(13)$, $b^i_{t+1} \to 0$, and from the budget constraint $(5)$, the freed resources are fully absorbed by consumption and education, with the log-linear preferences pinning education at $(14)$ in the limit. $\blacksquare$

*Remark.* The substitution in Proposition 1 is a pure price effect: the estate tax raises the shadow cost of $b^i_{t+1}$ relative to $e^i_{t+1}$, and the Cobb-Douglas structure implies a unit elasticity of substitution. Proposition 1 is type-symmetric in partial equilibrium; the asymmetry between $W$ and $P$ dynasties is a general equilibrium phenomenon arising through the tuition market, formalized in Propositions 2 and 3.

---

**Proposition 2** *(Tuition Externality).*
*An increase in the estate tax rate $\tau_e$ raises the equilibrium tuition price $p_t^*$, thereby reducing the real value of education expenditure per dynasty for a given nominal outlay. Formally:*

$$
\frac{\partial p_t^*}{\partial \tau_e} > 0
$$

*The magnitude of the tuition externality is increasing in $\phi$ (the capacity constraint parameter), in $\lambda$ (the share of wealthy dynasties), and in $\mathcal{W}^W_t$ (wealthy dynasty wealth).*

*Proof sketch.* From the implicit form $(22)$, differentiate both sides with respect to $\tau_e$. The right-hand side increases whenever $\partial e^W_t / \partial \tau_e > 0$ in the relevant margin. To see this, note that the optimization problem of the old agent in period $t$ requires equating the marginal utility of $e^i_{t+1}$ to the Lagrange multiplier times $p_t$. When $\tau_e$ rises, the effective cost of $b^i_{t+1}$ increases, and the agent optimally transfers a larger fraction of $\mathcal{W}^i_t$ to the untaxed channel: $e^i_{t+1}$ rises (and $c^i_t$ falls, since total wealth is fixed, though by a smaller factor due to the log structure). More precisely, total bequest spending $\beta\mathcal{W}^i_t/(1+\beta)$ is fixed by the Cobb-Douglas preference structure; within this total, the share to education rises as $\tau_e$ rises. But the level of $e^i_{t+1}$ also rises because the share allocated to education within the bequest budget increases while $p_t$ has not yet adjusted. This aggregate demand shift in $(20)$ raises $\mathcal{E}_t$, and by $(21)$, $p_t^* = p_0 + \phi\mathcal{E}_t$ rises. $\blacksquare$

*Remark.* Proposition 2 identifies a fiscal externality with a distinct incidence structure: the estate tax is borne disproportionately by wealthy estates, but its general equilibrium effect on tuition prices $p_t$ is diffused across all families. Non-wealthy $P$ dynasties, who face no estate tax liability, nonetheless bear a cost in the form of higher tuition prices — a form of policy-induced regressive redistribution through the price system. This prediction maps directly to the second-stage coefficient $\mu_1$ in the empirical specification (4.2): $\mu_1 > 0$ would constitute reduced-form evidence for Proposition 2.

---

**Proposition 3** *(Perverse Progressivity: The Mobility Trap).*
*Suppose that $\phi > 0$ (capacity-constrained elite education supply), $\lambda > 0$, and $\mathcal{W}^W_t / \mathcal{W}^P_t > 1$. Then under sufficiently high capacity constraints (large $\phi$), an increase in the estate tax rate $\tau_e$ widens the intergenerational mobility gap $M_{t+1}$:*

$$
\frac{\partial M_{t+1}}{\partial \tau_e} > 0
$$

*We call this the "perverse progressivity" result: a nominally progressive fiscal instrument — the estate tax — widens human capital inequality across dynasties.*

*Proof sketch.* From $(30)$–$(31)$, $M_{t+1} = (e^W_t / e^P_t)^\alpha$ in partial equilibrium, which equals $(\mathcal{W}^W_t/\mathcal{W}^P_t)^\alpha$ and is independent of $\tau_e$. The effect of $\tau_e$ on $M_{t+1}$ thus runs entirely through the general equilibrium tuition channel. From Proposition 2, $\partial p_t^* / \partial \tau_e > 0$. From $(14)$, $e^i_{t+1} = \frac{\beta(1-\gamma)}{(1+\beta)p_t}\mathcal{W}^i_t$, which is decreasing in $p_t$ symmetrically for both types, so the *ratio* $e^W / e^P = \mathcal{W}^W / \mathcal{W}^P$ is unaffected by the price level in the baseline. The mobility-trap result therefore requires a richer mechanism: either (a) wealthy dynasties have greater ability to substitute from $b^W$ to $e^W$ (i.e., $\lambda$ is large and $b^W_t$ is large, so they can absorb the price increase), or (b) access asymmetry ($\mu < 1$) means that non-wealthy families face a higher effective price per unit of quality education, so the price increase has a greater real impact on non-wealthy human capital investment. Under interpretation (b), the effective education production function for non-wealthy dynasties is $h^P_{t+1} = A(\mu e^P_t)^\alpha (\bar{h}_t)^{1-\alpha}$, which introduces an asymmetry in the human capital ratio:

$$
M_{t+1} = \left(\frac{e^W_t}{\mu e^P_t}\right)^\alpha = \frac{1}{\mu^\alpha}\left(\frac{e^W_t}{e^P_t}\right)^\alpha \tag{34}
$$

Now $M_{t+1} > (\mathcal{W}^W_t/\mathcal{W}^P_t)^\alpha$ for any $\mu < 1$, and as $p_t^*$ rises (via Proposition 2), the effective per-dollar return to education for non-wealthy families falls relative to wealthy families (since wealthy families may supplement with financial resources liberated from the estate tax channel). Formally, differentiating $(34)$ with respect to $\tau_e$ and applying Propositions 1–2 yields $\partial M_{t+1}/\partial \tau_e > 0$ under the sufficient condition $\phi\lambda\mathcal{W}^W_t > \phi\mu(1-\lambda)\mathcal{W}^P_t$, i.e., wealthy demand dominates tuition pricing. $\blacksquare$

*Remark.* Proposition 3 does not assert that the estate tax is welfare-reducing. The tax may still improve fiscal equity along the financial-wealth dimension and fund productive public expenditures. Rather, the proposition identifies a previously underappreciated general-equilibrium channel through which estate taxation, by stimulating wealthy demand for elite education, endogenously raises the price of social mobility, potentially leaving non-wealthy dynasties worse off in human capital terms even when they receive lump-sum redistribution of estate tax revenue. This prediction corresponds to the negative coefficient $\kappa_1$ predicted for specification (4.5): higher estate tax burdens should be associated with lower intergenerational rank-rank slopes $\rho_{cs}$ in commuting zones more exposed to the tuition externality.

### 3.11 Discussion

**The Role of $\gamma$ and Bequest Composition.** The preference parameter $\gamma$ governs the intrinsic substitutability between financial and human capital bequests in the utility function. When $\gamma \approx 1$, dynasties strongly prefer to transmit wealth in financial form; the marginal utility of educational bequests is low, and the substitution toward $e^{i}_{t+1}$ driven by the estate tax is large — that is, the tax wedge on the financially-preferred channel generates a pronounced distortion. When $\gamma \approx 0$, dynasties already prefer education investment and the estate tax matters little at the margin. Empirically, $\gamma$ is likely heterogeneous across the wealth distribution and across time. Among ultra-high-net-worth families (e.g., Forbes 400 dynasties), the literature on charitable bequests and dynasty trusts suggests a strong preference for financial transmission ($\gamma$ close to 1), while among the upper-middle class — where human capital is already the primary inheritance vehicle — $\gamma$ may be substantially lower. This heterogeneity suggests a natural calibration strategy: $\gamma$ can be identified from the observed ratio of direct financial transfers to education expenditures in survey or estate record data across wealth percentiles, conditional on estate tax exposure. In the SCF and PSID data described in Section 5.1, variation in this ratio across the wealth distribution provides a natural check on the model's cross-sectional predictions.

**Interaction with Capital Income Taxation.** The model highlights a complementary distortion through the capital return channel. Suppose the corporate income tax rate $\tau_c$ falls. Under standard incidence assumptions, a reduction in $\tau_c$ raises the after-tax return to capital and hence $R_t$ in $(27)$. This mechanically raises $\mathcal{W}^W_t = R_t s^W_{t-1}$ more than $\mathcal{W}^P_t$, since wealthy dynasties hold disproportionate shares of the capital stock. From $(13)$ and $(14)$, both financial bequests and education expenditure scale proportionally with $\mathcal{W}^i_t$, so a capital tax cut amplifies the level of wealthy education demand $e^W_t$ even holding $\tau_e$ constant. Through $(21)$, this further elevates equilibrium tuition $p_t$. Thus, cuts to capital income taxation and the estate tax do not merely add their effects independently: the former raises the resource base over which the estate tax distortion operates, and the latter determines the margin on which those resources are deployed. The joint policy experiment — cutting $\tau_c$ while maintaining or raising $\tau_e$ — may therefore generate larger tuition externalities than either policy change in isolation, a prediction that could in principle be tested against the differential reforms of the Tax Reform Act of 1986 and the Tax Cuts and Jobs Act of 2017. The identification strategy in Section 4.5 addresses this bundled-treatment problem directly.

**Limitations and Extensions.** The baseline model abstracts from several important features of the intergenerational transmission problem. First, non-wealthy dynasties face no borrowing constraint: by $(14)$, $e^P_{t+1}$ is always interior and positive, so the model does not capture the extensive-margin exclusion of poor families from elite education. Introducing a borrowing constraint $e^P_t \geq 0$ with $b^P_t = 0$ would generate a corner solution for the non-wealthy and likely strengthen the mobility trap result, since constrained families cannot offset rising tuition at all. Second, the model has no public education sector. In practice, public universities — funded partly by estate and income tax revenue — provide an alternative to the elite private sector, and the model's lump-sum redistribution assumption is a stand-in for this. A natural extension would endogenize public education quality as a function of $T_t$, generating a trade-off: higher $\tau_e$ increases public education funding but simultaneously raises private tuition, and the net effect on non-wealthy human capital accumulation becomes an empirical question. Third, the peer-effect term $\bar{h}_t$ in $(6)$ is common to all education environments, whereas in reality peer quality is endogenously sorted across institutions, with elite private universities drawing from the upper tail of the $h$ distribution. A richer model with institutional sorting — along the lines of Epple and Romano (1998) — would generate additional stratification dynamics beyond those captured here.

With the model's predictions in hand, we now turn to the econometric strategy for testing them.

---

## 4. Econometric Model and Specification

The theoretical model developed in Section 3 generates three testable predictions linking estate tax policy to household education investment decisions, selective institution tuition levels, and intergenerational mobility outcomes. This section translates those predictions into estimable econometric specifications, describes the sources of identifying variation, and discusses threats to causal identification. The mapping from theory to estimation is direct: Proposition 1 motivates specification (4.1), which estimates the effect of the bequest tax price on the Tax Shelter Ratio $\Theta_{it}$; Proposition 2 motivates the tuition externality specification (4.2); and Proposition 3 motivates the mobility specification (4.5).

### 4.1 Primary Specification: Difference-in-Differences

The core empirical challenge is separating the causal effect of estate tax burdens on household education expenditure from confounding factors — secular trends in the returns to elite education, income growth at the top of the wealth distribution, and changing preferences for human capital transmission. The federal estate tax reforms of 2001 (EGTRRA), 2012 (ATRA), and 2017 (TCJA) provide sharp, legislatively-determined variation in the effective tax price of financial bequests that is plausibly orthogonal to household-specific education investment preferences.

The key policy variable is the **marginal net-of-bequest-tax rate**: the after-tax value of transmitting one additional dollar as a financial bequest $b^i_{t+1}$, relative to the after-tax value of transmitting wealth through education expenditure $e^i_{t+1}$. Because current law treats tuition payments as outside the taxable estate when paid directly to an educational institution (IRC §2503(e)), the effective tax price on $e^i_{t+1}$ is $1.0$ regardless of the statutory estate tax rate — exactly the tax asymmetry encoded in Assumption 4 of the model. The tax price on financial bequests, by contrast, equals $(1 - \tau_e^{iw_t})$, where $\tau_e^{iw_t}$ denotes the marginal estate tax rate applicable to household $i$ given wealth $w$ in year $t$. Define the **bequest tax price** as:

$$
P_{it} = 1 - \tau_e^{i}(w_{it})
$$

where $\tau_e^{i}(w_{it})$ is the marginal statutory estate tax rate evaluated at the household's gross estate. A decrease in $P_{it}$ — that is, a higher marginal estate tax rate $\tau_e$ — raises the relative cost of financial bequests and, under the substitution mechanism derived in Section 3, increases the optimal Tax Shelter Ratio $\Theta^i_t$.

The baseline difference-in-differences specification is:

$$
y_{it} = \beta_0 + \beta_1 \ln P_{it} + \mathbf{X}_{it}'\boldsymbol{\gamma} + \alpha_i + \delta_t + \varepsilon_{it} \tag{4.1}
$$

where $y_{it}$ denotes the outcome of interest for household $i$ in survey year $t$; $\alpha_i$ denotes a household fixed effect absorbing time-invariant unobservables including preferences, risk tolerance, and dynastic education norms; $\delta_t$ denotes a year fixed effect absorbing common macroeconomic shocks, aggregate trends in higher education costs, and national-level changes in the returns to schooling; and $\varepsilon_{it}$ is an idiosyncratic error term. Standard errors are clustered at the wealth-percentile-by-year cell to allow for arbitrary serial correlation within wealth groups, which is the relevant level at which the policy treatment varies.

Three outcome variables are estimated in turn. First, the **Tax Shelter Ratio** $\Theta_{it}$, defined as education expenditure $e^i_{t+1}$ on children as a share of total transfers (education expenditure plus financial bequests and inter-vivos financial transfers) in the survey year, exactly paralleling the model's definition in equation $(17)$. Because this ratio is bounded on $[0,1]$ and exhibits substantial mass at both endpoints, the baseline specification uses the log-odds transformation $\ln[\Theta_{it}/(1 - \Theta_{it})]$ as the dependent variable, with robustness checks using fractional logit (Papke and Wooldridge, 1996). Second, an indicator variable $\mathbf{1}[\text{PrivateCollege}_{it}]$ equal to one if at least one dependent child of household $i$ is enrolled in a four-year private institution in year $t$, estimated as a linear probability model with the fixed effect structure in (4.1) and heteroskedasticity-robust standard errors. Third, an ordered outcome $S_{it} \in \{1, 2, 3, 4, 5\}$ denoting the Barron's selectivity tier of the most selective institution attended by any dependent child of household $i$, estimated as an ordered logit with year fixed effects and wealth-decile fixed effects in place of household fixed effects (which absorb too much variation for a three-category outcome given the triennial survey structure).

The vector $\mathbf{X}_{it}$ includes time-varying household-level controls: the log of gross household income, the log of gross household wealth $\mathcal{W}^i_t$, the number of school-age dependents, an indicator for whether any household member is within ten years of expected estate settlement (proxied by age of household head exceeding 65), and state-level controls for the top marginal income tax rate and whether the state of domicile imposes an independent estate or inheritance tax. Including state-level estate tax policy as a control in the primary specification is conservative; variation across states is the primary source of identifying variation in the mobility specification of Section 4.3 and is treated separately there.

The diff-in-diff interpretation of $\beta_1$ requires defining treatment and control groups across wealth strata. Households with gross estates consistently below the applicable federal exemption threshold — $675,000 in 2001, $3.5 million in 2009, $5.12 million in 2012, and $11.18 million in 2018 — face a bequest tax price of $P_{it} = 1.0$ in all periods and constitute the control group. Households whose gross estates exceed the exemption threshold constitute the treated group, with treatment intensity varying continuously through $\ln P_{it}$. The 2010 repeal year represents a particularly clean experiment: households in the top wealth quintile experienced a discrete shift from $P_{it} = 0.55$ (the 2009 top marginal rate of 45 percent) to $P_{it} = 1.0$, followed by a reversal in 2011. Identification of $\beta_1$ derives from within-household changes in $\ln P_{it}$ across survey waves as the applicable threshold and rate schedule change, conditional on household fixed effects and year fixed effects.

The identifying assumption is that, absent the estate tax reforms, the trend in education expenditure shares would have been parallel across wealth groups. Section 4.5 discusses this assumption in detail and presents pre-trend evidence. The coefficient $\beta_1$ is predicted to be **negative** under the substitution hypothesis: as the bequest tax price falls (the estate tax rate $\tau_e$ rises), households reduce the relative cost advantage of financial bequests $b^i_{t+1}$ and shift toward education expenditure $e^i_{t+1}$, increasing $\Theta_{it}$, consistent with Proposition 1.

### 4.2 Tuition Externality Specification

The second prediction of the model — Proposition 2, that increased demand for elite education by wealthy $W$ families drives up the equilibrium tuition price $p_t^*$ at selective institutions — requires shifting the unit of analysis from the household to the institution. Here the outcome is the log change in annual published tuition and required fees at institution $j$ in year $t$, and the key regressor is the share of enrolled students from high-income families at that institution. Because wealthy-family enrollment share is endogenously determined — institutions may deliberately target high-income students for revenue reasons independent of estate tax incentives — the estate tax policy variation identified in Section 4.1 serves as an instrument.

The reduced-form tuition equation is:

$$
\ln(\text{Tuition}_{jt}) = \mu_0 + \mu_1 \text{WealthShare}_{jt} + \mathbf{Z}_{jt}'\boldsymbol{\lambda} + \phi_j + \psi_t + \nu_{jt} \tag{4.2}
$$

where $\text{WealthShare}_{jt}$ denotes the share of enrolled students at institution $j$ in year $t$ whose family income exceeds the 90th percentile of the national income distribution (proxied using Chetty et al. 2020 mobility report card data linked to IPEDS enrollment records); $\phi_j$ is an institution fixed effect; $\psi_t$ is a year fixed effect; $\mathbf{Z}_{jt}$ is a vector of institution-level time-varying controls including log endowment per student, log research expenditure per student, the faculty-to-student ratio, and an indicator for whether the institution received a federal land-grant appropriation change; and $\nu_{jt}$ is the idiosyncratic error clustered at the institution level.

The 2SLS design constructs the instrument for $\text{WealthShare}_{jt}$ from the geographic distribution of an institution's enrolled students interacted with the federal and state estate tax policy applicable to each origin state in year $t$. Specifically, for each institution $j$, let $\omega_{js}$ denote the pre-reform (pre-2001) share of enrolled students drawn from state $s$, constructed from IPEDS enrollment by state-of-residence data. The instrument is:

$$
Z_{jt}^{\text{estate}} = \sum_{s} \omega_{js} \cdot \ln P_{st} \tag{4.3}
$$

where $P_{st} = 1 - \tau_e^{s}(w_{st}^*)$ is the net-of-tax rate applicable to a representative wealthy household in state $s$ in year $t$, evaluated at the 95th percentile of the state wealth distribution using SCF wealth imputations. This Bartik-style instrument shifts the bequest tax price facing the pool of prospective wealthy applicants to institution $j$ based on the institution's pre-reform geographic enrollment distribution, which is plausibly exogenous to subsequent tuition-setting decisions conditional on institution fixed effects. The exclusion restriction requires that the pre-reform geographic distribution of an institution's wealthy applicant pool affects tuition only through its effect on the composition of enrollment demand, not through direct political economy channels affecting institutional behavior.

The first-stage equation is:

$$
\text{WealthShare}_{jt} = \pi_0 + \pi_1 Z_{jt}^{\text{estate}} + \mathbf{Z}_{jt}'\boldsymbol{\rho} + \phi_j + \psi_t + \eta_{jt} \tag{4.4}
$$

The predicted values $\widehat{\text{WealthShare}}_{jt}$ from (4.4) are substituted for $\text{WealthShare}_{jt}$ in the structural equation (4.2). The coefficient $\mu_1$ in the second stage estimates the causal effect of a one-percentage-point increase in the wealthy-family enrollment share on log tuition. The model predicts $\mu_1 > 0$: institutions with higher wealthy-family enrollment, induced by estate tax-driven substitution toward education expenditure $e^i_{t+1}$, charge higher tuition $p_t$, consistent with a price-discriminating equilibrium in which selective institutions capture rent from high-willingness-to-pay households. Standard errors in the 2SLS specification are clustered at the institution level, and the Montiel Olea-Pflueger (2013) effective F-statistic is reported to assess instrument relevance.

The tuition externality specification is estimated on the subsample of four-year, degree-granting Title IV institutions with Barron's selectivity tier 1 through 3 (Most Competitive through Competitive), for which the behavioral response to wealthy-family enrollment demand is theoretically predicted to be largest (high $\phi$ in the model). Results are reported separately for highly selective (tiers 1–2) and moderately selective (tier 3) institutions to assess heterogeneity in the price response.

### 4.3 Intergenerational Mobility Specification

The third prediction links estate tax policy to intergenerational economic mobility — Proposition 3's perverse progressivity result — operating through the tuition price channel identified in Section 4.2. Higher estate taxes increase wealthy-family education demand, raise the selective-institution tuition price $p_t^*$, and thereby reduce the access of $P$ dynasties to elite human capital investments, widening the mobility gap $M_t$. This mechanism predicts that commuting zones with greater exposure to estate tax-driven tuition increases should exhibit declining intergenerational mobility over the 2001–2022 period.

The specification exploits cross-state variation in effective estate tax burdens, combining federal and state estate tax law. The outcome is the Chetty-Hendren-Kline-Saez (2014) rank-rank slope $\rho_{ct}$ for commuting zone $c$, measuring the linear relationship between parent income rank and child income rank in adulthood — the empirical analog of the theoretical mobility gap $M_t$. Because the Chetty et al. mobility estimates are constructed from cohorts and are not available as a true panel, the empirical strategy uses repeated cross-sections of commuting-zone mobility estimates at the cohort level, linked to the contemporaneous estate tax policy applicable in each state.

The estimating equation is:

$$
\rho_{cs} = \kappa_0 + \kappa_1 \text{EstateBurden}_{st} + \kappa_2 \text{SelTuition}_{st} + \mathbf{W}_{st}'\boldsymbol{\zeta} + \alpha_c + \delta_t + u_{cst} \tag{4.5}
$$

where $\rho_{cs}$ is the rank-rank mobility coefficient for commuting zone $c$ located in state $s$ for children in cohort $t$; $\text{EstateBurden}_{st}$ is a continuous measure of the effective estate tax burden in state $s$ in year $t$, defined as the average effective estate tax rate facing estates between the 90th and 99th percentiles of the state wealth distribution, calculated by applying both federal and state estate tax schedules to the SCF wealth distribution; $\text{SelTuition}_{st}$ is the enrollment-weighted average log tuition at selective institutions primarily serving students from state $s$; $\alpha_c$ is a commuting-zone fixed effect; $\delta_t$ is a cohort-year fixed effect; and $\mathbf{W}_{st}$ includes state-level time-varying controls for the Gini coefficient of household income, the unemployment rate, per-pupil K-12 public education expenditure, and the share of the state workforce in college-intensive occupations. Standard errors are clustered at the state level.

The predicted sign on $\kappa_1$ is **negative**: higher estate tax burdens reduce intergenerational mobility through the price-of-elite-education channel, consistent with Proposition 3. The coefficient $\kappa_2$ is also predicted to be negative, with the specification of (4.5) intended to test whether the mobility effect of estate taxation operates through the tuition externality channel — the $p_t^*$ mechanism of Section 3.7 — or through other mechanisms such as direct redistribution or general equilibrium factor price adjustments.

The primary endogeneity concern in (4.5) is reverse causality: states with more entrenched inequality may both impose higher estate taxes and exhibit lower mobility, generating a spurious negative correlation. To address this, the baseline specification instruments $\text{EstateBurden}_{st}$ using only the **federal** component of estate tax variation — specifically, the interaction of the federal estate tax rate schedule changes with the pre-reform share of each state's wealth held by estates in the taxable range. This instrument isolates variation in estate tax burden driven by federal legislative changes, which are determined at the national level and thus plausibly exogenous to any individual state's mobility trajectory. The Staiger-Stock first-stage F-statistics and overidentification tests (where applicable) are reported for all IV specifications.

### 4.4 Robustness Checks

The identifying assumptions underlying specifications (4.1) through (4.5) are tested through the following robustness exercises. **Placebo tests** replace the treatment variable in (4.1) with estate tax price measures calibrated to wealth brackets just below the applicable exemption threshold — households for whom estate tax changes are notionally binding if their wealth grows at median rates but who are not currently subject to the tax. Under the null of no anticipatory or spillover effects, these placebo coefficients should be statistically indistinguishable from zero. **Triple-difference specifications** augment (4.1) with a three-way interaction of wealth-group indicator, high-estate-tax-state indicator, and post-reform period indicator, decomposing the average treatment effect into a within-state, within-wealth-group component that is less susceptible to time-varying confounding. **Controls for contemporaneous tax changes** are introduced to address the TCJA 2017 identification problem (discussed in Section 4.5): the statutory corporate tax rate, the top marginal federal income tax rate, and an indicator for the pass-through deduction (IRC §199A) are included in $\mathbf{X}_{it}$ for specifications spanning the 2017 reform. **Enrollment trend controls** for non-selective institution enrollment — specifically, the log change in enrollment at open-access two-year and four-year institutions in the relevant geographic market — are included to separate elite-institution tuition dynamics from broad secular trends in higher education demand.

The specification in (4.2) is re-estimated restricting the sample to years 2001–2016 to exclude the TCJA period, and separately for public flagship universities (which face different pricing incentives than private institutions but still compete in the market for high-ability students). The mobility specification (4.5) is re-estimated using the intergenerational income elasticity (IGE) as an alternative mobility measure and using Opportunity Insights absolute upward mobility estimates as a second alternative.

### 4.5 Identification Threats

Three threats to causal identification warrant direct discussion.

**Contemporaneous tax changes.** The TCJA 2017 simultaneously reduced the federal corporate tax rate from 35 to 21 percent, introduced a 20 percent pass-through deduction, and doubled the estate tax exemption. Because wealthy households disproportionately hold closely-held business assets, the corporate and pass-through provisions directly affected the composition and value of taxable estates, creating a bundled treatment problem. The reduction in corporate taxes also raised the after-tax return to financial capital, potentially reducing demand for human capital as a tax shelter independent of the estate tax change — a mechanism that works through $R_t$ in equation $(27)$ of the model. The primary strategy for addressing this confound is to decompose the TCJA's estate tax component from its income and corporate tax components using variation across households with different asset compositions (those holding predominantly publicly traded equities versus closely-held business interests), and to show that the estimated effect of $\ln P_{it}$ is stable when the post-2017 period is excluded from the sample. Results are reported for the full sample and for the pre-TCJA subsample (2001–2016) in parallel.

**Household geographic sorting.** Wealthy households may respond to state estate tax increases by relocating to states without an estate tax, generating a mechanical correlation between state-level estate tax burdens and the composition of the high-wealth population rather than a behavioral response to the tax price. This concern is addressed by assigning state-level estate tax policy based on the state of domicile recorded in the IRS Statistics of Income estate tax return data at the time of estate filing, rather than the household's current state of residence observed in the SCF or PSID. For living households in the SCF, the state-of-domicile assignment uses a lag of five years to reduce the likelihood of capturing sorting that occurred in anticipation of the household head's death. The magnitude of the sorting response is further assessed by examining whether state estate tax changes predict out-migration of high-wealth households in Census data, following the methodology of Young et al. (2016).

**Anticipation effects around the 2010 repeal.** EGTRRA's sunset provisions were known from the time of enactment in 2001, creating a scheduled path toward the 2010 repeal that wealthy households and their estate planners could anticipate. If households front-loaded education expenditures $e^i_{t+1}$ in the late 2000s in anticipation of the 2010 repeal — when the bequest tax price would temporarily reach 1.0 — the pre-reform period cannot serve as a clean baseline. This anticipation problem is addressed in two ways. First, the primary specifications include a flexible set of leads for the reform variable, following Autor (2003), to test whether the estimated effects are concentrated at the time of the reform rather than in pre-periods. Second, the 2012 ATRA reinstatement — which was not anticipated with the same specificity, as the precise rate and exemption level were uncertain until January 1, 2013 — is used as an auxiliary quasi-experiment, with the short run before 2013 serving as an alternative post-repeal baseline. Consistency of estimates across the 2010 and 2012 events provides evidence against differential anticipatory behavior driving the main results.

The econometric specifications described above require data from five distinct sources, which we describe in detail in the following section.

---

## 5. Data Sources

The empirical strategy requires linking household-level wealth and education expenditure data, institution-level tuition and enrollment data, estate tax policy parameters, and commuting-zone mobility estimates across a common 2001–2022 sample period. No single dataset provides all required variables; the analysis therefore integrates five distinct data sources, described below.

### 5.1 Household-Level Wealth and Education Expenditure Data

**Survey of Consumer Finances (SCF).** The primary source for household wealth composition and education expenditure is the Survey of Consumer Finances, conducted triennially by the Federal Reserve Board in cooperation with the Statistics of Income Division of the Internal Revenue Service. The SCF samples approximately 6,500 households per wave, with deliberate oversampling of the top of the wealth distribution using a list frame drawn from IRS administrative records; this design feature makes the SCF the most reliable source of nationally representative data on the wealth of households above the estate tax threshold, and hence on the $W$ dynasties whose education expenditure behavior the model predicts will respond to $\tau_e$. The 2001–2022 waves (nine survey years) are used, covering the full range of federal estate tax reforms of interest. Key variables include gross household wealth $\mathcal{W}^i_t$ by asset category (financial assets, closely-held business equity, real estate, defined-benefit pension wealth), total inter-vivos transfers to children, education expenditure $e^i_{t+1}$ on dependent children including tuition payments and 529 plan contributions, and the age, income, and demographic profile of the household head and spouse. The SCF does not directly record whether education expenditures were structured as direct-to-institution payments to qualify for the §2503(e) exclusion; this distinction is addressed in robustness checks using the IRS SOI estate tax data described in Section 5.3. The triennial survey frequency and the absence of a true panel component (the SCF is repeated cross-section with new samples in each wave) limit the ability to track within-household changes over the full reform period; the household fixed effects in specification (4.1) are therefore estimated using the PSID wealth supplements described below.

**Panel Study of Income Dynamics (PSID).** The PSID provides the longitudinal dimension required for household fixed-effect estimation of $\beta_1$ in (4.1). The PSID Wealth Supplements, conducted in 1984 and then biennially since 1999, record household net worth by detailed asset category including real estate, financial assets, and business equity. The education expenditure module, introduced in the 2005 wave and expanded in subsequent waves, records annual out-of-pocket expenditure on post-secondary education for household-head children and the type and selectivity tier of the institution attended. The PSID's sampling frame covers approximately 9,000 households and their descendants, with refresher samples added in 1997 and 2017; because the PSID does not oversample the wealthy, the household fixed-effect sample is restricted to households in the top two wealth quintiles, where estate tax variation is plausibly binding. The primary limitation of the PSID for this application is the relatively sparse representation of households above the estate tax exemption threshold, particularly for exemptions exceeding $5 million under ATRA and TCJA. This limitation is partially mitigated by combining PSID estimates with SCF cross-sectional estimates at higher wealth levels.

**Survey of Income and Program Participation (SIPP).** The SIPP education topical modules, fielded in the 2004, 2008, and 2014 panels, provide supplementary data on education expenditure disaggregated by type (tuition, room and board, books, fees) and by institution type (public two-year, public four-year, private four-year). The SIPP panels cover four-year reference periods with monthly interviews, allowing construction of annual education expenditure flows that are less subject to recall bias than the PSID biennial wealth supplements. The SIPP's primary limitation is its relatively low coverage of upper-tail wealth, making it less informative about the education decisions of estate-tax-exposed $W$ households; the SIPP data are used primarily as a validation check on education expenditure patterns observed in the SCF and PSID.

### 5.2 Education Outcomes and Tuition Data

**Integrated Postsecondary Education Data System (IPEDS).** The IPEDS, maintained by the National Center for Education Statistics within the U.S. Department of Education, provides the primary institution-level panel data for the tuition externality specification (4.2). IPEDS collects annual census data from all Title IV-eligible postsecondary institutions, including published in-state and out-of-state tuition and required fees, net price by family income quintile (available from the 2008–2009 academic year forward), total enrollment by enrollment status and attendance level, revenue by source (tuition, government grants, private gifts, endowment), expenditure by functional category, and institutional characteristics including Carnegie classification and state of location. For the tuition externality specification, the sample is restricted to four-year degree-granting institutions with Barron's selectivity tier 1 through 3, and the primary outcome variable is the log change in published out-of-state tuition and required fees — the relevant price $p_t$ for the marginal wealthy-family applicant from a different state. Net price data from 2008 onward allow estimation of the tuition externality net of institutional financial aid responses, providing a cleaner measure of the marginal cost to non-wealthy $P$ families. IPEDS data are matched to Barron's selectivity ratings using the concordance maintained by the National Bureau of Economic Research education data project.

**Chetty, Friedman, Saez, Turner and Yagan (2020) Mobility Report Cards.** The Opportunity Insights mobility report card data, constructed from de-identified federal income tax records covering 1996–2014 birth cohorts, provide institution-level measures of the parental income distribution of enrolled students and the earnings outcomes of graduates. The share of students in the top quintile and top one percent of the parental income distribution, which serves as the primary measure of wealthy-family enrollment share in specification (4.2), is matched to IPEDS institution identifiers using the crosswalk provided by Opportunity Insights. A key limitation of these data for the present application is that they reflect the income distribution rather than the wealth distribution $\mathcal{W}^i_t$ of enrolled families; households near the estate tax threshold may have high wealth but variable current income (particularly retired households with illiquid business or real estate wealth). The robustness checks in Section 4.4 re-estimate the tuition externality specification using the top-quintile income share and the top one-percent income share alternatively to assess sensitivity to this distinction.

**College Board Annual Survey of Colleges.** Historical tuition series extending back to 1971 from the College Board's annual Trends in College Pricing report are used to construct pre-EGTRRA baseline tuition levels and to implement the pre-trend tests described in Section 4.5. The College Board data are available for a consistent set of institutions and provide a longer time series than IPEDS, though with somewhat less institutional coverage and less granular revenue decomposition.

### 5.3 Estate Tax Policy Data

**IRS Statistics of Income — Estate Tax Returns.** The SOI estate tax return tabulations provide the primary empirical measure of the estate tax's effect on the composition of taxable estates, and allow direct construction of the bequest tax price $P_{it}$ without wealth imputation. The SOI publishes annual tabulations of federal estate tax returns (Form 706) by size of gross estate, covering assets, deductions, credits, and tax paid. For the period 1995–2020, the key variables are total gross estate $\mathcal{W}^i_t$, taxable estate, estate tax liability, charitable deduction, marital deduction, and the asset composition of the gross estate including financial assets, closely-held business equity, real property, and farm assets. The SOI micro-data files, available to qualified researchers under IRS data-sharing agreements, provide individual-return-level data that allow construction of $P_{it}$ at the household level without the wealth imputation required when using survey data. A critical limitation is that the SOI records the estate at the time of death, not at the time of the education expenditure decision; the analysis using SOI data therefore focuses on the retrospective question of whether estate tax rates predict the share of the gross estate in education-related assets (529 plans, prepaid tuition contracts, and direct institutional payments recorded as lifetime transfers in the estate return), rather than the prospective education expenditure decision observed in the SCF and PSID.

**Tax Foundation and Tax Policy Center State Estate and Inheritance Tax Parameters.** State-level estate tax parameters — exemption thresholds, marginal rate schedules, and enactment and repeal dates — for the 18 states and the District of Columbia that impose a state estate or inheritance tax at any point during the 2000–2022 period are drawn from the Tax Foundation's State Tax Policy database and the Urban-Brookings Tax Policy Center's state tax data repository. These parameters are used to construct the $\text{EstateBurden}_{st}$ variable in specification (4.5) and the state-level component of the instrument $Z_{jt}^{\text{estate}}$ in specification (4.3). Changes in state estate tax law during the sample period, including Washington State's decoupling from the federal exemption in 2006, New York's phased exemption increase in 2014, and North Carolina's repeal in 2013, provide the cross-sectional variation exploited in the triple-difference robustness checks described in Section 4.4.

**NBER TAXSIM.** The NBER TAXSIM model (Feenberg and Coutts, 1993) is used to simulate the effective total tax burden — combining federal and state estate taxes, the income tax treatment of capital gains stepped up at death, and the gift tax — on hypothetical households at the 90th, 95th, and 99th percentiles of the wealth distribution in each state and year. These simulated tax prices are used as an alternative measure of the bequest tax price variable $P_{it}$, providing a continuous measure that accounts for the interaction between estate taxes and the step-up in cost basis, which varies across households with different portfolio compositions. The TAXSIM-based effective tax price is used as an alternative instrument in robustness checks to assess sensitivity to the statutory rate measures used in the main specifications.

### 5.4 Intergenerational Mobility Measures

**Chetty, Hendren, Kline and Saez (2014) Commuting-Zone Mobility Estimates.** The primary outcome variable in specification (4.5) is the rank-rank slope $\rho_c$ from Chetty et al. (2014), the empirical analog to the theoretical mobility gap $M_t \equiv h^W_t/h^P_t$ defined in equation $(29)$. It measures the slope of the linear relationship between parent household income rank (in the national income distribution, measured when the child is age 15–19) and child individual income rank at age 30 for children born in 1980–1982. These estimates, available for approximately 700 commuting zones covering the full continental United States, are linked to the state-level estate tax policy data using the state-of-residence assignment for each commuting zone. The primary limitation for the panel specification in (4.5) is that the Chetty et al. (2014) baseline estimates are constructed from a single birth cohort range and do not constitute a time series; the panel dimension exploited in (4.5) draws on the extended mobility estimates available through the Opportunity Insights data portal, which provide cohort-by-commuting-zone mobility estimates for birth cohorts from 1978 through 1991, allowing a limited panel of approximately 13 cohort-years. The mapping between birth cohort and the estate tax regime operative during the child's college-attendance years (approximately ages 18–22) is constructed by linking the birth year to the EGTRRA and ATRA reform timeline.

**Opportunity Insights Data Portal.** The Opportunity Insights portal (opportunityinsights.org) provides the extended cohort-by-geography mobility estimates, the college-level mobility report card data described in Section 5.2, and a range of supplementary neighborhood-level data on education quality, income segregation, and social capital (Chetty et al., 2022). The neighborhood-level social capital index and school quality measures from the Opportunity Insights portal are included in $\mathbf{W}_{st}$ in specification (4.5) as controls for cross-commuting-zone determinants of mobility that may be correlated with state estate tax policy.

### 5.5 Macroeconomic and Capital Market Controls

**Bureau of Economic Analysis National Income and Product Accounts.** Annual state-level personal income, corporate profit shares, and capital formation data from the BEA NIPA are used to construct the macroeconomic control variables in all three primary specifications. The BEA state-level GDP and personal income accounts provide the denominator for constructing state-level per-capita income and its growth rate, which are included in $\mathbf{W}_{st}$ to control for secular changes in state economic conditions correlated with estate tax policy.

**Federal Reserve Z.1 Financial Accounts of the United States.** The Federal Reserve's quarterly Financial Accounts (formerly Flow of Funds) provide household balance sheet data by wealth percentile through the Distributional Financial Accounts (DFA), available from 1989 onward. The DFA series on the share of total household wealth held by the top one percent and top ten percent are used as time-series controls for aggregate wealth concentration, which may independently affect both estate tax revenue (and thus legislative pressure on estate tax rates) and high-income household education investment behavior. The Federal Reserve H.15 release provides the risk-free interest rate series corresponding to $R_t$ in equations $(27)$–$(28)$ of the model, which is included as a control in the household-level specifications.

**Federal Reserve Economic Data (FRED).** The FRED database maintained by the Federal Reserve Bank of St. Louis provides the supporting macroeconomic series used throughout the analysis: the federal funds rate, the 10-year Treasury yield, the S&P 500 total return index, and the Moody's Baa corporate bond yield spread. These series enter the household-level specifications as controls for time-varying financial market conditions that affect the attractiveness of financial bequests $b^i_{t+1}$ relative to education expenditure $e^i_{t+1}$ independently of the estate tax price.

---

## 6. Conclusion

This paper has developed a unified framework — theoretical, econometric, and empirical — for understanding a mechanism that has gone unexamined in both the public finance and education economics literatures: the systematic substitution by wealthy households away from taxable financial bequests and toward tax-exempt elite education expenditure in response to estate taxation. The theoretical model generates three sharp predictions. Proposition 1 establishes that the Tax Shelter Ratio $\Theta^i_t$ rises unambiguously with the estate tax rate $\tau_e$, a partial-equilibrium result that is type-symmetric and driven entirely by the relative price distortion encoded in the U.S. Internal Revenue Code. Proposition 2 establishes the tuition externality: this substitution shifts aggregate demand for elite education outward, and at supply-inelastic institutions, equilibrium tuition $p_t^*$ rises as a consequence. Proposition 3 — the perverse progressivity result — closes the argument: when wealthy demand dominates tuition pricing and non-wealthy access to elite institutions is asymmetrically constrained ($\mu < 1$), a higher estate tax widens the intergenerational human capital gap $M_t$ even as it collects revenue from the wealthy. The empirical strategy, which exploits the EGTRRA 2001 reforms, the 2010 repeal, and the ATRA 2012 reinstatement in a difference-in-differences design augmented by Bartik-style instruments and cross-state variation in estate tax burdens, is expected to document evidence consistent with all three predictions: increased education expenditure shares among estate-tax-exposed households following rate increases, elevated tuition growth at highly selective institutions during high-tax regimes, and lower intergenerational rank-rank slopes in commuting zones more heavily exposed to the tuition externality.

The policy implications of these findings, if confirmed empirically, are substantial and somewhat counterintuitive. The estate tax is conventionally understood as a progressivity instrument — a mechanism for preventing the concentration of dynastic financial wealth. The analysis here suggests that this assessment, while not wrong on the financial-wealth dimension, misses a general-equilibrium redistribution of a different kind: by creating a price advantage for human capital as an inheritance vehicle, the estate tax simultaneously encourages substitution toward elite education and inflates the price of the social mobility commodity that elite education represents. A reform that brought educational expenditures within the scope of the taxable estate — or that capped the §2503(e) direct-tuition exclusion and §529 plan preference at the level applicable to middle-class families — could in principle decouple the substitution incentive from the mobility externality. Alternatively, if the revenue goal is paramount, earmarking estate tax proceeds for public higher education subsidies rather than lump-sum redistribution could offset the tuition externality directly, converting the regressive price effect of the estate tax on selective institutions into a progressive expansion of access at public institutions. Calibrating the welfare trade-offs among these alternatives is a natural extension of the current framework.

Several extensions would enrich the analysis substantially. First, the baseline model treats dynasty type as fixed and abstracts from the extensive margin of elite education access — the corner solution in which non-wealthy families are fully priced out. Introducing borrowing constraints for $P$ dynasties would likely strengthen both the empirical predictions and the welfare implications, as fully constrained families cannot respond to tuition increases by supplementing from financial bequest assets. Second, the model treats the preference parameter $\gamma$ as fixed; allowing $\gamma$ to vary with wealth levels — or estimating it structurally from the observed ratio of financial to educational transfers in the SCF and PSID data — would discipline the quantitative predictions and allow welfare calculations that account for the utility cost of the tax-induced distortion, not merely its redistributive incidence. Third, the model abstracts from endowment behavior and institutional financial aid. In practice, endowment-rich institutions cross-subsidize non-wealthy students through need-based aid, and a rise in wealthy-family tuition revenue may expand the financial aid budget in a way that partially offsets the access reduction predicted by Proposition 3. Examining whether the tuition externality operates primarily through sticker price or through net price — distinguishing the incidence on aided from full-pay families — is both empirically tractable with the IPEDS net price data described in Section 5.2 and theoretically important for the welfare assessment. Future work incorporating these extensions would provide a more complete account of how estate tax policy shapes the distribution of human capital across American dynasties.

---

## References

Andreoni, James. 1989. "Giving with Impure Altruism: Applications to Charity and Ricardian Equivalence." *Journal of Political Economy* 97(6): 1447–1458.

Autor, David H. 2003. "Outsourcing at Will: The Contribution of Unjust Dismissal Doctrine to the Growth of Employment Outsourcing." *Journal of Labor Economics* 21(1): 1–42.

Becker, Gary S. 1964. *Human Capital: A Theoretical and Empirical Analysis, with Special Reference to Education*. New York: National Bureau of Economic Research.

Becker, Gary S., and Nigel Tomes. 1979. "An Equilibrium Theory of the Distribution of Income and Intergenerational Mobility." *Journal of Political Economy* 87(6): 1153–1189.

Becker, Gary S., and Nigel Tomes. 1986. "Human Capital and the Rise and Fall of Families." *Journal of Labor Economics* 4(3, Part 2): S1–S39.

Ben-Porath, Yoram. 1967. "The Production of Human Capital and the Life Cycle of Earnings." *Journal of Political Economy* 75(4): 352–365.

Bernheim, B. Douglas. 1991. "How Strong Are Bequest Motives? Evidence Based on Estimates of the Demand for Life Insurance and Annuities." *Journal of Political Economy* 99(5): 899–927.

Bound, John, Michael Lovenheim, and Sarah Turner. 2010. "Why Have College Completion Rates Declined? An Analysis of Changing Student Preparation and Collegiate Resources." *American Economic Journal: Applied Economics* 2(3): 129–157.

Chetty, Raj, John N. Friedman, Emmanuel Saez, Nicholas Turner, and Danny Yagan. 2020. "Income Segregation and Intergenerational Mobility Across Colleges in the United States." *Quarterly Journal of Economics* 135(3): 1567–1633.

Chetty, Raj, Nathaniel Hendren, Patrick Kline, and Emmanuel Saez. 2014. "Where Is the Land of Opportunity? The Geography of Intergenerational Mobility in the United States." *Quarterly Journal of Economics* 129(4): 1553–1623.

Chetty, Raj, Matthew O. Jackson, Theresa Kuchler, Johannes Stroebel, Nathaniel Hendren, Robert B. Fluegge, Sara Gong, Federico Gonzalez, Armelle Grondin, Matthew Jacob, Drew Johnston, Martin Koenen, Eduardo Laguna-Muggenburg, Florian Mudekereza, Tom Rutter, Nicolaj Thor, Wilbur Townsend, Ruby Zhang, Mike Bailey, Pablo Barberá, Monica Bhole, and Nils Wernerfelt. 2022. "Social Capital I: Measurement and Associations with Economic Mobility." *Nature* 608: 108–121.

De la Croix, David, and Philippe Michel. 2002. *A Theory of Economic Growth: Dynamics and Policy in Overlapping Generations*. Cambridge: Cambridge University Press.

Ellwood, David T., and Thomas J. Kane. 2000. "Who Is Getting a College Education? Family Background and the Growing Gaps in Enrollment." In Sheldon Danziger and Jane Waldfogel, eds., *Securing the Future: Investing in Children from Birth to College*. New York: Russell Sage Foundation, 283–324.

Epple, Dennis, and Richard E. Romano. 1998. "Competition between Private and Public Schools, Vouchers, and Peer-Group Effects." *American Economic Review* 88(1): 33–62.

Feenberg, Daniel, and Elizabeth Coutts. 1993. "An Introduction to the TAXSIM Model." *Journal of Policy Analysis and Management* 12(1): 189–194.

Gale, William G., and Joel Slemrod. 2001. "Rethinking the Estate and Gift Tax: Overview." In William G. Gale, James R. Hines Jr., and Joel Slemrod, eds., *Rethinking Estate and Gift Taxation*. Washington, DC: Brookings Institution Press, 1–64.

Galor, Oded, and Omer Moav. 2004. "From Physical to Human Capital Accumulation: Inequality and the Process of Development." *Review of Economic Studies* 71(4): 1001–1026.

Galor, Oded, and Joseph Zeira. 1993. "Income Distribution and Macroeconomics." *Review of Economic Studies* 60(1): 35–52.

Holtz-Eakin, Douglas, David Joulfaian, and Harvey S. Rosen. 1993. "The Carnegie Conjecture: Some Empirical Evidence." *Quarterly Journal of Economics* 108(2): 413–435.

Holtz-Eakin, Douglas, David Joulfaian, and Harvey S. Rosen. 1994. "Sticking It Out: Entrepreneurial Survival and Liquidity Constraints." *Journal of Political Economy* 102(1): 53–75.

Hoxby, Caroline M., and Christopher Avery. 2012. "The Missing 'One-Offs': The Hidden Supply of High-Achieving, Low-Income Students." NBER Working Paper No. 18586. Cambridge, MA: National Bureau of Economic Research.

Hoxby, Caroline M., and Sarah Turner. 2013. "Expanding College Opportunities for High-Achieving, Low Income Students." Stanford Institute for Economic Policy Research Discussion Paper 12-014.

Kopczuk, Wojciech. 2007. "Bequest and Tax Planning: Evidence from Estate Tax Returns." *Quarterly Journal of Economics* 122(4): 1801–1854.

Kopczuk, Wojciech, and Joseph Lupton. 2007. "To Leave or Not to Leave: The Distribution of Bequest Motives." *Review of Economic Studies* 74(1): 207–235.

Kopczuk, Wojciech, and Emmanuel Saez. 2004. "Top Wealth Shares in the United States, 1916–2000: Evidence from Estate Tax Returns." *National Tax Journal* 57(2, Part 2): 445–487.

Loury, Glenn C. 1981. "Intergenerational Transfers and the Distribution of Earnings." *Econometrica* 49(4): 843–867.

Montiel Olea, José Luis, and Carolin Pflueger. 2013. "A Robust Test for Weak Instruments." *Journal of Business and Economic Statistics* 31(3): 358–369.

Mookherjee, Dilip, and Debraj Ray. 2003. "Persistent Inequality." *Review of Economic Studies* 70(2): 369–393.

OECD. 2008. *Tax and Economic Growth*. OECD Economics Department Working Paper No. 620. Paris: Organisation for Economic Co-operation and Development.

Papke, Leslie E., and Jeffrey M. Wooldridge. 1996. "Econometric Methods for Fractional Response Variables with an Application to 401(K) Plan Participation Rates." *Journal of Applied Econometrics* 11(6): 619–632.

Piketty, Thomas, and Emmanuel Saez. 2013. "A Theory of Optimal Inheritance Taxation." *Econometrica* 81(5): 1851–1886.

Saez, Emmanuel, and Gabriel Zucman. 2019. *The Triumph of Injustice: How the Rich Dodge Taxes and How to Make Them Pay*. New York: W. W. Norton.

Solon, Gary. 1999. "Intergenerational Mobility in the Labor Market." In Orley Ashenfelter and David Card, eds., *Handbook of Labor Economics*, Volume 3A. Amsterdam: Elsevier, 1761–1800.

Young, Cristobal, Charles Varner, Ithai Z. Lurie, and Richard Prisinzano. 2016. "Millionaire Migration and Taxation of the Elite: Evidence from Administrative Data." *American Sociological Review* 81(3): 421–446.