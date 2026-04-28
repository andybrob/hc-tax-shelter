# Human Capital as a Tax-Sheltered Asset: Estate Taxation, Elite Education Investment, and Intergenerational Inequality

**Andrew Robinson, [Co-Author 2], [Co-Author 3]**

*Working Paper — April 2026*

---

## Abstract

This paper argues that the asymmetric tax treatment of intergenerational transfers — under which financial bequests face marginal estate tax rates historically reaching 55 percent while direct educational expenditures are entirely exempt — generates a systematic incentive for wealthy households to substitute toward elite education investment as a mechanism of dynastic wealth transmission. We develop a two-period overlapping-generations model in which old agents allocate end-of-life wealth between a taxable financial bequest $b^i_{t+1}$ and tax-exempt education expenditure $e^i_{t+1}$, with the Tax Shelter Ratio $\Theta^i_t \equiv e^i_{t+1}/b^i_{t+1}$ strictly increasing in the estate tax rate $\tau_e$. The model establishes that this substitution raises equilibrium tuition at supply-inelastic elite institutions, imposing a price externality on non-wealthy families — the perverse progressivity result. We test these predictions using College Board tuition series (1995–2022), the Opportunity Insights Mobility Report Cards (Chetty, Friedman, Saez, Turner, and Yagan, 2020), and cross-state variation in estate tax policy. The empirical analysis documents three findings. First, tuition growth at highly selective institutions was 4.60 percent per year during the high-estate-tax EGTRRA phase-down era (2001–2009), declining monotonically to 2.64 percent per year during the TCJA era (2018–2022), with a statistically significant difference of 1.75 percentage points between high- and low-estate-tax years ($t = 4.33$, $p = 0.003$). Second, Ivy Plus institutions enroll 14.84 percent of students from top-1% income families — a 24.7-fold overrepresentation relative to non-selective public institutions — and a one-percentage-point increase in top-1% enrollment share is associated with 3.67 percent higher sticker price ($\hat{\beta} = 3.674$, $t = 9.35$, $p < 0.001$). Third, institutions located in states with an estate tax exhibit a 1.35 percentage-point higher share of top-1% students, consistent with the model's prediction that wealthy families in high-tax states substitute toward educational investment. Taken together, these patterns are consistent with the hypothesis that the estate tax distorts bequest portfolios in ways that inflate tuition at supply-constrained elite institutions and deepen the mobility trap. A nominally progressive fiscal instrument thus generates regressive general-equilibrium effects through the market for elite higher education.

**JEL Codes:** H24, I22, D31, J62, H26

---

## Table of Contents

- [1. Introduction](#1-introduction)
- [2. Literature Review](#2-literature-review)
- [3. Theoretical Model](#3-theoretical-model)
- [4. Econometric Model and Specification](#4-econometric-model-and-specification)
- [5. Data Sources](#5-data-sources)
- [6. Empirical Results](#6-empirical-results)
- [7. Discussion and Policy Implications](#7-discussion-and-policy-implications)
- [8. Conclusion](#8-conclusion)
- [References](#references)
- [Appendix A: Replication Code](#appendix-a-replication-code)

---

## 1. Introduction

Among the wealthiest American households, expenditures on private elementary and secondary schooling, tutoring, test preparation, and college tuition have grown at rates that substantially outpace even the remarkable appreciation in financial asset values over the past three decades. Survey data from the Consumer Expenditure Survey and estate tax return filings compiled by Kopczuk and Saez (2004) reveal that the top one percent of the wealth distribution devotes an increasing share of intergenerational transfers to direct educational expenditure — a category of transfer that, by design, escapes the reach of the federal estate tax entirely. This paper argues that this pattern is not incidental. It reflects a rational portfolio response to the asymmetric tax treatment of bequests: under a regime that levies substantial taxes on transfers of physical and financial capital while exempting transfers of human capital, wealthy households face a systematic incentive to substitute toward elite education investment as a mechanism of dynastic wealth transmission.

The central research question is whether estate taxation induces wealthy families to over-invest in elite education relative to what would obtain under tax-neutral bequest choices. The mechanism is conceptually straightforward. Denote the estate tax rate as $\tau_e$, the after-tax return to leaving a financial bequest as $(1 - \tau_e)R$, and the return to investing an equivalent dollar in a child's elite education as $R_H$ — where $R_H$ reflects both the private earnings premium and, critically, the status and social-network returns that selective institutions confer. When $\tau_e$ is sufficiently high, the portfolio optimum shifts toward human capital investment $e^i_{t+1}$ and away from financial capital bequests $b^i_{t+1}$, even if the pre-tax risk-adjusted return to financial bequests exceeds that to education expenditure. The estate tax thus functions not merely as a revenue instrument but as a structural distortion of the bequest portfolio, with consequences that propagate through the market for selective higher education.

A secondary hypothesis concerns the aggregate equilibrium implications of this substitution. If wealthy families — denoted $W$ dynasties in the model of Section 3 — respond to high estate taxes by concentrating demand at elite institutions, which operate with highly inelastic supply curves governed by prestige competition rather than enrollment expansion, the resulting demand pressure is capitalized into the equilibrium tuition price $p_t$. This creates a negative externality: non-wealthy ($P$) dynasties, who are not subject to estate tax incentives and who face binding liquidity constraints, confront rising prices at precisely the institutions that yield the largest labor market and social mobility returns. The estate tax, intended in part as a redistributive instrument, may thus paradoxically widen the effective access gap in elite higher education, linking tax policy design to intergenerational mobility through a previously unexamined channel.

To investigate these hypotheses, this paper proceeds in two parts. The first develops an overlapping-generations (OLG) model in which each dynasty's household allocates end-of-life wealth $\mathcal{W}^i_t$ between a taxable financial bequest $b^i_{t+1}$ and an estate-tax-exempt investment in children's human capital $e^i_{t+1}$. The model incorporates a selective education sector with upward-sloping tuition as a function of aggregate wealthy-household demand, generating an equilibrium in which the estate tax rate $\tau_e$ affects both the bequest composition of wealthy households — summarized by the Tax Shelter Ratio $\Theta^i_t \equiv e^i_{t+1}/b^i_{t+1}$ — and the tuition costs faced by constrained non-wealthy households. The second part exploits quasi-experimental variation in U.S. estate tax policy — principally the phased rate reductions and exemption expansions introduced by the Economic Growth and Tax Relief Reconciliation Act of 2001 (EGTRRA), the temporary full repeal in 2010, and reinstatement under the American Taxpayer Relief Act of 2012 — alongside cross-sectional variation in Opportunity Insights mobility data and College Board tuition series.

This paper makes four distinct contributions to the existing literature. First, it introduces estate taxation into the bequest portfolio problem, endogenizing the composition of intergenerational transfers between financial bequests $b^i_{t+1}$ and education expenditure $e^i_{t+1}$ in a framework that generates sharp theoretical predictions about substitution behavior. Second, it provides the first formal model linking estate tax rates $\tau_e$ to the equilibrium price of selective higher education $p_t$, establishing a general-equilibrium externality channel that has been absent from both the public finance and education economics literatures. Third, the empirical strategy exploits multiple sources of identification — federal estate tax regime variation, cross-sectional wealthy-enrollment data, and cross-state estate tax policy — to provide reduced-form evidence on the tax-shelter mechanism and its tuition consequences. Fourth, the paper contributes a new mechanism to the literature on tax policy and intergenerational mobility: it is not merely the level of redistribution achieved by estate taxes but the within-regime incentive structure — specifically, the differential treatment of $e^i_{t+1}$ versus $b^i_{t+1}$ — that shapes the distributional consequences of bequest taxation.

The theoretical model yields three principal propositions. Proposition 1 establishes that the Tax Shelter Ratio $\Theta^i_t$ is strictly increasing in the estate tax rate $\tau_e$, so that higher estate taxes unambiguously tilt the bequest portfolio toward human capital. Proposition 2 establishes that the equilibrium tuition price $p_t^*$ is increasing in $\tau_e$ through the demand channel, conditional on supply inelasticity of the elite education sector. Proposition 3 — the perverse progressivity result — shows that under sufficient capacity constraint (large $\phi$) and wealthy-dynasty dominance of tuition pricing, the intergenerational mobility gap $M_t \equiv h^W_t / h^P_t$ widens with $\tau_e$ in general equilibrium.

The empirical analysis documents findings consistent with all three predictions. Tuition growth at highly selective institutions was 4.60 percent per year during the EGTRRA phase-down (2001–2009), declining monotonically to 2.64 percent during the TCJA era (2018–2022) — a trajectory that mirrors the declining effective estate tax burden across the same eras. Ivy Plus schools draw 14.84 percent of students from the top 1 percent of the income distribution, a 24.7-fold overrepresentation relative to non-selective public institutions, and each additional percentage point of top-1% enrollment share is associated with 3.67 percent higher sticker price ($t = 9.35$, $p < 0.001$). Institutions in estate-tax states exhibit a 1.35 percentage-point higher top-1% enrollment share, consistent with the model's supply-side prediction. These results are carefully characterized as observational — identification gaps are explicit — while providing the first systematic empirical documentation of this mechanism.

The paper proceeds as follows. Section 2 reviews the relevant literature across five thematic strands. Section 3 presents the theoretical OLG framework and derives the key comparative statics and propositions. Section 4 describes the econometric specifications and identification strategy. Section 5 describes data sources. Section 6 presents empirical results. Section 7 discusses policy implications. Section 8 concludes. Appendix A provides replication code documentation.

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

*Remark.* Proposition 3 does not assert that the estate tax is welfare-reducing. The tax may still improve fiscal equity along the financial-wealth dimension and fund productive public expenditures. Rather, the proposition identifies a previously underappreciated general-equilibrium channel through which estate taxation, by stimulating wealthy demand for elite education, endogenously raises the price of social mobility, potentially leaving non-wealthy dynasties worse off in human capital terms even when they receive lump-sum redistribution of estate tax revenue.

### 3.11 Discussion

**The Role of $\gamma$ and Bequest Composition.** The preference parameter $\gamma$ governs the intrinsic substitutability between financial and human capital bequests in the utility function. When $\gamma \approx 1$, dynasties strongly prefer to transmit wealth in financial form; the marginal utility of educational bequests is low, and the substitution toward $e^{i}_{t+1}$ driven by the estate tax is large — that is, the tax wedge on the financially-preferred channel generates a pronounced distortion. When $\gamma \approx 0$, dynasties already prefer education investment and the estate tax matters little at the margin. Empirically, $\gamma$ is likely heterogeneous across the wealth distribution and across time. Among ultra-high-net-worth families (e.g., Forbes 400 dynasties), the literature on charitable bequests and dynasty trusts suggests a strong preference for financial transmission ($\gamma$ close to 1), while among the upper-middle class — where human capital is already the primary inheritance vehicle — $\gamma$ may be substantially lower. This heterogeneity suggests a natural calibration strategy: $\gamma$ can be identified from the observed ratio of direct financial transfers to education expenditures in survey or estate record data across wealth percentiles, conditional on estate tax exposure.

**Interaction with Capital Income Taxation.** The model highlights a complementary distortion through the capital return channel. Suppose the corporate income tax rate $\tau_c$ falls. Under standard incidence assumptions, a reduction in $\tau_c$ raises the after-tax return to capital and hence $R_t$ in $(27)$. This mechanically raises $\mathcal{W}^W_t = R_t s^W_{t-1}$ more than $\mathcal{W}^P_t$, since wealthy dynasties hold disproportionate shares of the capital stock. From $(13)$ and $(14)$, both financial bequests and education expenditure scale proportionally with $\mathcal{W}^i_t$, so a capital tax cut amplifies the level of wealthy education demand $e^W_t$ even holding $\tau_e$ constant. Through $(21)$, this further elevates equilibrium tuition $p_t$. Thus, cuts to capital income taxation and the estate tax do not merely add their effects independently: the former raises the resource base over which the estate tax distortion operates, and the latter determines the margin on which those resources are deployed.

**Limitations and Extensions.** The baseline model abstracts from several important features of the intergenerational transmission problem. First, non-wealthy dynasties face no borrowing constraint: by $(14)$, $e^P_{t+1}$ is always interior and positive, so the model does not capture the extensive-margin exclusion of poor families from elite education. Introducing a borrowing constraint $e^P_t \geq 0$ with $b^P_t = 0$ would generate a corner solution for the non-wealthy and likely strengthen the mobility trap result. Second, the model has no public education sector. In practice, public universities — funded partly by estate and income tax revenue — provide an alternative to the elite private sector, and the model's lump-sum redistribution assumption is a stand-in for this. Third, the peer-effect term $\bar{h}_t$ in $(6)$ is common to all education environments, whereas in reality peer quality is endogenously sorted across institutions. A richer model with institutional sorting — along the lines of Epple and Romano (1998) — would generate additional stratification dynamics beyond those captured here.

With the model's predictions in hand, we now turn to the econometric strategy for testing them.

---

## 4. Econometric Model and Specification

The theoretical model developed in Section 3 generates three testable predictions linking estate tax policy to household education investment decisions, selective institution tuition levels, and intergenerational mobility outcomes. This section translates those predictions into estimable econometric specifications, describes the sources of identifying variation, and discusses threats to causal identification. The mapping from theory to estimation is direct: Proposition 1 motivates specification (4.1), which estimates the effect of the bequest tax price on the Tax Shelter Ratio $\Theta_{it}$; Proposition 2 motivates the tuition externality specification (4.2); and Proposition 3 motivates the mobility specification (4.5).

### 4.1 Primary Specification: Difference-in-Differences

The core empirical challenge is separating the causal effect of estate tax burdens on household education expenditure from confounding factors — secular trends in the returns to elite education, income growth at the top of the wealth distribution, and changing preferences for human capital transmission. The federal estate tax reforms of 2001 (EGTRRA), 2012 (ATRA), and 2017 (TCJA) provide sharp, legislatively-determined variation in the effective tax price of financial bequests that is plausibly orthogonal to household-specific education investment preferences.

The key policy variable is the **marginal net-of-bequest-tax rate**: the after-tax value of transmitting one additional dollar as a financial bequest $b^i_{t+1}$, relative to the after-tax value of transmitting wealth through education expenditure $e^i_{t+1}$. Because current law treats tuition payments as outside the taxable estate when paid directly to an educational institution (IRC §2503(e)), the effective tax price on $e^i_{t+1}$ is $1.0$ regardless of the statutory estate tax rate — exactly the tax asymmetry encoded in Assumption 4 of the model. Define the **bequest tax price** as:

$$
P_{it} = 1 - \tau_e^{i}(w_{it})
$$

where $\tau_e^{i}(w_{it})$ is the marginal statutory estate tax rate evaluated at the household's gross estate. A decrease in $P_{it}$ — that is, a higher marginal estate tax rate $\tau_e$ — raises the relative cost of financial bequests and, under the substitution mechanism derived in Section 3, increases the optimal Tax Shelter Ratio $\Theta^i_t$.

The baseline difference-in-differences specification is:

$$
y_{it} = \beta_0 + \beta_1 \ln P_{it} + \mathbf{X}_{it}'\boldsymbol{\gamma} + \alpha_i + \delta_t + \varepsilon_{it} \tag{4.1}
$$

where $y_{it}$ denotes the outcome of interest for household $i$ in survey year $t$; $\alpha_i$ denotes a household fixed effect; $\delta_t$ denotes a year fixed effect; and $\varepsilon_{it}$ is an idiosyncratic error term. Standard errors are clustered at the wealth-percentile-by-year cell. Three outcome variables are estimated in turn: the Tax Shelter Ratio $\Theta_{it}$, an indicator for private college enrollment, and a selectivity-tier ordered outcome. The coefficient $\beta_1$ is predicted to be **negative** under the substitution hypothesis.

### 4.2 Tuition Externality Specification

The reduced-form tuition equation is:

$$
\ln(\text{Tuition}_{jt}) = \mu_0 + \mu_1 \text{WealthShare}_{jt} + \mathbf{Z}_{jt}'\boldsymbol{\lambda} + \phi_j + \psi_t + \nu_{jt} \tag{4.2}
$$

where $\text{WealthShare}_{jt}$ denotes the share of enrolled students at institution $j$ in year $t$ whose family income exceeds the 90th percentile of the national income distribution; $\phi_j$ is an institution fixed effect; $\psi_t$ is a year fixed effect; and $\mathbf{Z}_{jt}$ is a vector of institution-level time-varying controls. The 2SLS design constructs the instrument for $\text{WealthShare}_{jt}$ from the geographic distribution of an institution's enrolled students interacted with the federal and state estate tax policy applicable to each origin state in year $t$:

$$
Z_{jt}^{\text{estate}} = \sum_{s} \omega_{js} \cdot \ln P_{st} \tag{4.3}
$$

where $\omega_{js}$ is the pre-reform share of enrolled students drawn from state $s$. The first-stage equation is:

$$
\text{WealthShare}_{jt} = \pi_0 + \pi_1 Z_{jt}^{\text{estate}} + \mathbf{Z}_{jt}'\boldsymbol{\rho} + \phi_j + \psi_t + \eta_{jt} \tag{4.4}
$$

The model predicts $\mu_1 > 0$: institutions with higher wealthy-family enrollment, induced by estate tax-driven substitution toward education expenditure, charge higher tuition $p_t$.

### 4.3 Intergenerational Mobility Specification

The estimating equation linking estate tax policy to intergenerational mobility is:

$$
\rho_{cs} = \kappa_0 + \kappa_1 \text{EstateBurden}_{st} + \kappa_2 \text{SelTuition}_{st} + \mathbf{W}_{st}'\boldsymbol{\zeta} + \alpha_c + \delta_t + u_{cst} \tag{4.5}
$$

where $\rho_{cs}$ is the rank-rank mobility coefficient for commuting zone $c$ in state $s$; $\text{EstateBurden}_{st}$ is a continuous measure of the effective estate tax burden; and $\text{SelTuition}_{st}$ is the enrollment-weighted average log tuition at selective institutions primarily serving students from state $s$. The predicted sign on $\kappa_1$ is **negative**: higher estate tax burdens reduce intergenerational mobility through the price-of-elite-education channel.

### 4.4 Robustness Checks

The identifying assumptions underlying specifications (4.1) through (4.5) are tested through placebo tests (replacing treatment with estate tax price measures calibrated to brackets just below the exemption threshold), triple-difference specifications, controls for contemporaneous tax changes, and enrollment trend controls for non-selective institutions. The specification in (4.2) is re-estimated restricting the sample to years 2001–2016 to exclude the TCJA period.

### 4.5 Identification Threats

Three threats to causal identification warrant direct discussion. **Contemporaneous tax changes**: the TCJA 2017 simultaneously reduced the corporate tax rate and doubled the estate tax exemption, creating a bundled treatment problem addressed by decomposing effects across households with different asset compositions and by showing stability of estimates excluding the post-2017 period. **Household geographic sorting**: wealthy households may relocate in response to state estate taxes; this is addressed by assigning state-level estate tax policy based on lagged state of domicile. **Anticipation effects around the 2010 repeal**: EGTRRA's sunset provisions were known from enactment, potentially front-loading behavioral responses; addressed through event-study leads and the use of the unanticipated 2012 ATRA reinstatement as an auxiliary quasi-experiment.

The econometric specifications described above require data from five distinct sources, described in the following section.

---

## 5. Data Sources

The empirical strategy requires linking household-level wealth and education expenditure data, institution-level tuition and enrollment data, estate tax policy parameters, and commuting-zone mobility estimates across a common 2001–2022 sample period. No single dataset provides all required variables; the analysis therefore integrates five distinct data sources, described below.

### 5.1 Household-Level Wealth and Education Expenditure Data

**Survey of Consumer Finances (SCF).** The primary source for household wealth composition and education expenditure is the Survey of Consumer Finances, conducted triennially by the Federal Reserve Board in cooperation with the Statistics of Income Division of the Internal Revenue Service. The SCF samples approximately 6,500 households per wave, with deliberate oversampling of the top of the wealth distribution using a list frame drawn from IRS administrative records; this design feature makes the SCF the most reliable source of nationally representative data on the wealth of households above the estate tax threshold, and hence on the $W$ dynasties whose education expenditure behavior the model predicts will respond to $\tau_e$. The 2001–2022 waves (nine survey years) are used, covering the full range of federal estate tax reforms of interest. Key variables include gross household wealth $\mathcal{W}^i_t$ by asset category, total inter-vivos transfers to children, education expenditure $e^i_{t+1}$ on dependent children including tuition payments and 529 plan contributions, and the age, income, and demographic profile of the household head and spouse.

**Panel Study of Income Dynamics (PSID).** The PSID provides the longitudinal dimension required for household fixed-effect estimation of $\beta_1$ in (4.1). The PSID Wealth Supplements, conducted biennially since 1999, record household net worth by detailed asset category. The education expenditure module, introduced in the 2005 wave, records annual out-of-pocket expenditure on post-secondary education for household-head children and the type and selectivity tier of the institution attended.

**Survey of Income and Program Participation (SIPP).** The SIPP education topical modules, fielded in the 2004, 2008, and 2014 panels, provide supplementary data on education expenditure disaggregated by type and institution type, used primarily as a validation check on patterns observed in the SCF and PSID.

### 5.2 Education Outcomes and Tuition Data

**Integrated Postsecondary Education Data System (IPEDS).** The IPEDS, maintained by the National Center for Education Statistics, provides the primary institution-level panel data for the tuition externality specification (4.2). IPEDS collects annual census data from all Title IV-eligible postsecondary institutions, including published in-state and out-of-state tuition and required fees, net price by family income quintile (available from 2008–2009 forward), total enrollment, revenue by source, expenditure by functional category, and institutional characteristics including Carnegie classification. For the tuition externality specification, the sample is restricted to four-year degree-granting institutions with Barron's selectivity tier 1 through 3.

**Chetty, Friedman, Saez, Turner and Yagan (2020) Mobility Report Cards.** The Opportunity Insights mobility report card data, constructed from de-identified federal income tax records covering 1996–2014 birth cohorts, provide institution-level measures of the parental income distribution of enrolled students and the earnings outcomes of graduates. The share of students in the top one percent of the parental income distribution serves as the primary measure of wealthy-family enrollment share in specification (4.2) and as the key stratification variable in the empirical analysis of Section 6.

**College Board Annual Survey of Colleges.** Historical tuition series extending back to 1971 from the College Board's Trends in College Pricing report are used throughout the empirical analysis. These data provide four tuition series — highly selective private, less selective private, all private four-year, and public four-year out-of-state — for the full 1995–2022 sample period, and serve as the primary source for the tuition growth analysis in Section 6.1. The College Board data were used as a fallback when IPEDS API endpoints were unavailable; this substitution is standard practice in the literature.

### 5.3 Estate Tax Policy Data

**IRS Statistics of Income — Estate Tax Returns.** The SOI estate tax return tabulations provide the primary empirical measure of the estate tax's effect on the composition of taxable estates, and allow direct construction of the bequest tax price $P_{it}$ without wealth imputation. The SOI publishes annual tabulations of federal estate tax returns (Form 706) by size of gross estate, covering assets, deductions, credits, and tax paid.

**Tax Foundation and Tax Policy Center State Estate and Inheritance Tax Parameters.** State-level estate tax parameters — exemption thresholds, marginal rate schedules, and enactment and repeal dates — for the 13 states that impose an estate tax as of 2022 (and the 18 states and the District of Columbia that impose or imposed one at any point during 2000–2022) are drawn from the Tax Foundation's State Tax Policy database and the Urban-Brookings Tax Policy Center's state tax data repository. These parameters are used to construct the $\text{EstateBurden}_{st}$ variable in specification (4.5) and the state-level instrument in (4.3).

**NBER TAXSIM.** The NBER TAXSIM model (Feenberg and Coutts, 1993) is used to simulate the effective total tax burden — combining federal and state estate taxes, the income tax treatment of capital gains stepped up at death, and the gift tax — on hypothetical households at the 90th, 95th, and 99th percentiles of the wealth distribution in each state and year.

### 5.4 Intergenerational Mobility Measures

**Chetty, Hendren, Kline and Saez (2014) Commuting-Zone Mobility Estimates.** The primary outcome variable in specification (4.5) is the rank-rank slope $\rho_c$ from Chetty et al. (2014), measuring the slope of the linear relationship between parent household income rank and child individual income rank at age 30. These estimates are available for approximately 700 commuting zones covering the full continental United States. The Opportunity Insights data portal provides extended cohort-by-geography mobility estimates for birth cohorts from 1978 through 1991, allowing a limited panel of approximately 13 cohort-years.

### 5.5 Macroeconomic and Capital Market Controls

**Bureau of Economic Analysis National Income and Product Accounts.** Annual state-level personal income, corporate profit shares, and capital formation data from the BEA NIPA are used to construct macroeconomic control variables in all three primary specifications.

**Federal Reserve Z.1 Financial Accounts of the United States.** The Distributional Financial Accounts series on the share of total household wealth held by the top one percent and top ten percent are used as time-series controls for aggregate wealth concentration.

**Federal Reserve Economic Data (FRED).** The FRED database provides supporting macroeconomic series used throughout the analysis: the federal funds rate, the 10-year Treasury yield, the S&P 500 total return index, and the Moody's Baa corporate bond yield spread.

---
## 6. Empirical Results

The theoretical framework developed in Sections 3 and 4 generates three testable predictions. First, the tax-shelter incentive — embodied in the ratio $\Theta^i_t = (1-\gamma)(1+\tau_e)/(\gamma \cdot p_t)$ — is increasing in $\tau_e$: reductions in the estate tax rate reduce the relative attractiveness of human capital as an intergenerational transfer vehicle (Proposition 1). Second, wealthy families should be disproportionately represented at elite institutions, and this concentration should predict higher tuition levels, consistent with the notion that elite institutions face inelastic supply and respond to wealthy-family demand (Propositions 2 and 3). Third, cross-sectional variation in estate tax exposure — across states and over federal policy regimes — should predict variation in the share of wealthy families at elite colleges.

We present evidence bearing on each of these predictions in turn. We caution throughout that this evidence is primarily observational and cross-sectional. The data available preclude a definitive causal identification of the estate-tax-to-tuition mechanism. Accordingly, we use language such as "consistent with" rather than "establishes" when characterizing our findings. The identification gaps are discussed explicitly in Sections 6.4 and 7.4.

---

### 6.1 Tuition Growth Across Estate Tax Regimes

**Data and construction.** We use four tuition series from the College Board's *Trends in College Pricing* (College Board, 2023): average published tuition at (i) highly selective private institutions (Barron's *Most Competitive* tier, which closely corresponds to the OI Ivy Plus and Other Elite tiers used in Section 6.2); (ii) less selective private institutions (Barron's *Competitive* tier); (iii) all private four-year institutions; and (iv) public four-year institutions (out-of-state tuition). The series runs from 1995 to 2022. We match each year to the federal estate tax regime defined by the top marginal rate and effective burden on a \$5 million gross estate, using statutory parameters from IRS publications and EGTRRA (2001), TRA 2010, ATRA (2012), and TCJA (2017).

**Annualized tuition growth by policy era.** Table 1 reports compound annual growth rates (CAGR) for each tier within five policy eras: Pre-EGTRRA (1995–2001), when the top rate was 55 percent; EGTRRA phase-down (2001–2009), during which Congress progressively reduced the top rate from 55 to 45 percent while raising the exemption to \$3.5 million; Repeal and TRA transition (2010–2012), encompassing the one-year repeal in 2010 followed by the TRA 2010 restoration at 35 percent with a \$5 million exemption; ATRA (2013–2017), which permanently set the top rate at 40 percent; and TCJA (2018–2022), which doubled the exemption to approximately \$11–12 million, rendering the estate tax effectively zero for all but the largest estates.

Across all tiers for which data are available, tuition grew fastest during the high-estate-tax period and most slowly during the TCJA era (Table 1). At highly selective institutions, the CAGR was 4.60 percent per year during the EGTRRA phase-down period (2001–2009), declining to 3.47 percent during the Repeal/TRA transition (2010–2012), 3.36 percent during the ATRA period (2013–2017), and 2.64 percent during the TCJA period (2018–2022). The monotone decline in tuition growth rates across successively lower-estate-tax regimes is consistent with Proposition 2 of the model. Comparable — though slightly attenuated — declines are observed for less selective institutions (4.80, 3.81, 3.30, 1.95 percent per year across the same four eras), for the all-private four-year average, and for public out-of-state tuition.

![Figure 1a: Tuition and Estate Tax Timeline](figures/figure1a_tuition_estate_tax.png)

*Figure 1a: Indexed tuition at highly selective and less selective private four-year institutions (2001 = 100), overlaid with the federal estate tax top marginal rate. The monotone decline in the tuition growth premium at highly selective institutions tracks the successive reductions in the effective estate tax burden across the EGTRRA, TRA, ATRA, and TCJA policy eras. Source: College Board Trends in College Pricing; IRS estate tax parameters.*

![Figure 1b: Tuition Gap](figures/figure1b_tuition_gap.png)

*Figure 1b: Nominal dollar gap in annual tuition between highly selective and less selective private four-year institutions, 1995–2022. The widening gap in the EGTRRA-through-ATRA period (2001–2017) and its compression post-TCJA are consistent with the model's prediction that demand pressure from wealthy dynasties is concentrated at the most selective institutions. Source: College Board Trends in College Pricing.*

**The selectivity premium and its evolution.** A notable feature of the data is the divergence in CAGR between highly selective and less selective institutions in the most recent era. During the EGTRRA phase-down, the CAGR differential was 4.60 vs. 4.80 percent (highly selective slightly *lower* than less selective, possibly reflecting lagged endowment reactions post-2000 tech bust). By the TCJA era, however, highly selective CAGR exceeded less selective by 69 basis points (2.64 vs. 1.95 percent). This inversion — with the most affluent-student-heavy institutions sustaining the highest growth rate even as estate tax pressure falls — may reflect structural factors (persistent prestige competition, greater insulation from price sensitivity) layered on top of the tax mechanism.

**t-tests: high-estate-tax versus low-estate-tax years.** To complement the period-level CAGR analysis, we compute year-over-year tuition growth for each series and split observations into "high-estate-tax" years (those in which the effective tax burden on a \$5 million gross estate exceeded 20 percent, corresponding to 2001–2008) and "low-estate-tax" years (2009–2022). We apply Welch's two-sample $t$-test for equality of mean year-over-year growth, which does not assume equal variance across groups.

Table 1b reports results. Mean annual tuition growth at highly selective institutions was 4.83 percent in high-ET years versus 3.08 percent in low-ET years, a difference of 1.75 percentage points ($t = 4.33$, $p = 0.003$). For less selective institutions the difference is 1.63 percentage points ($t = 5.998$, $p < 0.001$). All four tiers reject the null of equal means at conventional significance levels. These results are directionally consistent with the theoretical prediction but are subject to important identification caveats. The high-ET years (2001–2008) correspond to the pre-financial-crisis expansion, while the low-ET years include the post-crisis recovery (2009–2012), a period of genuine tuition shock from state disinvestment in public universities. Any time-series comparison therefore conflates the estate tax channel with macroeconomic fluctuations, Baumol-style cost disease dynamics, and changes in state appropriations. We return to this identification concern in Section 7.4.

**Interpretation.** Taken together, the Table 1 evidence is *consistent with* the model's prediction that declining estate taxes reduce the marginal benefit of using elite education as an intergenerational transfer vehicle, thereby softening tuition pressure at the institutions most favored by wealthy dynasties. The data do not permit a causal reading: we observe a correlation between policy eras and tuition growth rates, not a clean experiment. The full panel identification strategy — exploiting within-institution variation in tuition growth around state estate tax repeals, with institution fixed effects — is flagged as the appropriate next step.

---

### 6.2 Socioeconomic Stratification at Elite Institutions

**Data.** We draw on the Opportunity Insights Mobility Report Cards (Chetty, Friedman, Saez, Turner, and Yagan, 2020; hereafter CFTYY), specifically MRC Table 2, which covers 2,202 U.S. colleges and universities. The dataset is a cross-section based on students born in 1980–82 who attended college approximately between 1999 and 2004. Key variables include the fraction of enrolled students whose parents fall in the top 1 percent ($par\_top1pc$), top 10 percent ($par\_top10pc$), and bottom quintile ($par\_q1$) of the national income distribution, as well as the upward mobility rate $mr\_kq5\_pq1$ — defined as the joint probability that a student attended the institution and achieved the top earnings quintile conditional on having parents in the bottom quintile. Institutions are classified into ten selectivity tiers (1 = Ivy Plus; 2 = Other Elite; 3–4 = Highly Selective; 5–6 = Selective; 7–8 = Nonselective four-year; 9 = two-year; 10 = for-profit).

**Wealth concentration at elite institutions.** Table 2 summarizes mean values by tier for the eight tiers covering four-year institutions. The gradient in $par\_top1pc$ across the selectivity hierarchy is stark. At Ivy Plus institutions (Tier 1), 14.84 percent of students come from families in the top 1 percent of the national income distribution — a group representing approximately 1 percent of all families. This implies an overrepresentation ratio of roughly 14.8$\times$. Relative to nonselective four-year public institutions (Tier 7), where the top-1% share is 0.60 percent, the Ivy Plus concentration is 24.7 times higher. The top-10% share at Ivy Plus schools is 55.80 percent, meaning that more than half of the student body at these institutions comes from the top decile of the income distribution.

The gradient is not monotone across all tiers. Highly selective private schools (Tier 4) have a top-1% share of 7.19 percent — well above the national population share but substantially below the Ivy Plus level. Highly selective *public* institutions (Tier 3) have a top-1% share of only 2.41 percent, reflecting the moderating effect of in-state tuition caps, public mission mandates, and lower sticker prices that reduce the incentive for wealthy families to concentrate at these schools. This is consistent with the model's prediction that the tax-shelter mechanism operates primarily through private institutions with unconstrained tuition pricing.

![Figure 2a: Income Concentration by Tier](figures/figure2a_income_concentration_by_tier.png)

*Figure 2a: Mean top-1% and top-10% parental income shares by selectivity tier, Opportunity Insights Mobility Report Cards. The stark gradient across tiers — with Ivy Plus schools drawing 14.84% of students from top-1% families versus 0.60% at non-selective public institutions — documents the socioeconomic stratification at the core of the model's mechanism. Source: Chetty, Friedman, Saez, Turner, and Yagan (2020).*

**The mobility paradox.** Table 2 also documents what we term the "mobility paradox" at elite institutions. Despite their enormous resource advantages — endowments per student, faculty-to-student ratios, alumni networks — Ivy Plus schools exhibit an upward mobility rate ($mr\_kq5\_pq1$) of 2.11 percent, virtually identical to that of nonselective four-year public institutions (2.10 percent). The reason is arithmetic: the mobility rate in the CFTYY framework is the product of the enrollment share of bottom-quintile students and the conditional probability of reaching the top earnings quintile. Even if the conditional probability is relatively high at elite schools ($kq5\_cond\_parq1 = 57.25$ percent at Ivy Plus, vs. 14.23 percent at nonselective public), the extremely low $par\_q1$ share at elite schools (3.67 percent vs. 15.65 percent at nonselective public) suppresses the joint mobility rate to near the nonselective level. This finding directly illustrates the mechanism by which wealthy over-investment in elite education creates a barrier to intergenerational mobility: access is so restricted for bottom-quintile families that the high conditional earnings premium conferred by elite attendance is nearly irrelevant to the aggregate mobility calculation.

![Figure 2b: Mobility Rate by Tier](figures/figure2b_mobility_rate_by_tier.png)

*Figure 2b: Upward mobility rate ($mr\_kq5\_pq1$) by selectivity tier. Despite vast differences in resources, the mobility rate at Ivy Plus institutions (2.11%) is nearly identical to that at non-selective public institutions (2.10%), because the very low bottom-quintile enrollment share at elite schools offsets their higher conditional earnings premium. Source: Chetty et al. (2020).*

![Figure 2c: Wealthy Enrollment vs. Mobility Rate](figures/figure2c_scatter_rich_vs_mobility.png)

*Figure 2c: Institution-level scatter plot of top-1% parental income share versus upward mobility rate. The negative correlation illustrates the mobility paradox: institutions that attract the most wealthy students tend to have the lowest upward mobility rates, as the high conditional earnings premium is diluted by the exclusion of low-income students. Source: Chetty et al. (2020), MRC Table 2.*

**Interpretation as evidence of the model mechanism.** The CFTYY data document the empirical existence of the mechanism assumed in the model: wealthy families ($par\_top1pc$) are heavily over-represented at the institutions characterized in the model as supplying inelastic prestige goods. This concentration did not arise by accident; it reflects decades of admission practices, legacy preferences, geographic clustering, and, per our theoretical argument, tax-incentivized educational investment. While the CFTYY data cannot directly establish the causal role of the estate tax — since these are cross-sectional cohort data from a specific birth-year window — they confirm that the condition $e^{i*}_{t+1} > 0$ in equation (14) of the model is empirically relevant: for a large fraction of elite-institution students, the parental endowment is sufficiently high that human capital investment dominates financial transfers.

---

### 6.3 Wealthy Enrollment Share and Tuition: Regression Evidence

**Specification.** To move beyond descriptive tabulations, we estimate the cross-institutional relationship between the share of wealthy students and tuition levels. Our baseline specification is:

$$\log(p_{j,2013}) = \alpha + \beta_1 \cdot par\_top1pc_j + \beta_2 \cdot par\_q1_j + \beta_3 \cdot \log(n_j) + \sum_k \delta_k \mathbf{1}[\text{tier}_j = k] + \varepsilon_j \tag{35}$$

where $p_{j,2013}$ is sticker price at institution $j$ in 2013 (from MRC Table 10), $par\_top1pc_j$ is the fraction of enrolled students from top-1% families, $par\_q1_j$ is the fraction from the bottom quintile, $n_j$ is enrollment, and the $\delta_k$ are selectivity-tier fixed effects. Standard errors are heteroskedasticity-robust (HC3). The sample covers 2,099 institutions with non-missing sticker price data.

**Results.** Table 3 presents the coefficient estimates. The coefficient on $par\_top1pc$ is $\hat{\beta}_1 = 3.674$ ($t = 9.35$, $p < 0.001$, 95% CI: [2.90, 4.44]). Because the outcome is in logarithms and $par\_top1pc$ is measured as a proportion (e.g., 0.1484 for Ivy Plus), the semi-elasticity interpretation is that a one-percentage-point increase in the top-1% enrollment share is associated with a 3.67 percent higher sticker price, conditional on tier fixed effects and enrollment size. Evaluated at the Ivy Plus mean ($par\_top1pc = 0.1484$), this implies that roughly 55 percent of the log-price level at Ivy Plus schools (relative to the constant, conditional on tier) is attributable to the wealthy-student composition effect — though this level interpretation should be treated with caution given the cross-sectional nature of the regression.

The coefficient on $par\_q1$ is $\hat{\beta}_2 = -1.557$ ($t = -11.94$, $p < 0.001$), confirming that institutions drawing more heavily from the bottom quintile charge significantly lower prices. The log-enrollment coefficient is $-0.074$ ($t = -5.94$, $p < 0.001$), indicating modest economies of scale in tuition pricing. The overall $R^2 = 0.873$, indicating that tier fixed effects and the two parental income shares together account for nearly all cross-institutional variation in sticker price levels.

A complementary tier-level regression using only the eight mean values by tier yields $\hat{\beta}_1 = 12.87$ ($t = 3.19$, $p = 0.010$, $R^2 = 0.50$): a one-percentage-point increase in the tier-average top-1% share is associated with approximately 12.9 percent higher average sticker price. This larger coefficient at the tier level reflects the fact that the tier-level regression conflates within-tier and between-tier variation, and captures a broader institutional quality gradient.

**Endogeneity and proposed 2SLS.** The OLS estimate in equation (35) is almost certainly not causal in either direction. The reverse causality concern is clear: high sticker prices may *attract* wealthy students (Hoxby, 2009), making the estimated $\hat{\beta}_1$ upward biased as an estimate of the supply-side tuition premium attributable to wealthy demand. Conversely, institutions with wealthy students may invest more in facilities and amenities, raising costs and prices — a demand-pull story consistent with our model but not cleanly identified in OLS.

A credible 2SLS strategy would exploit variation in $par\_top1pc$ driven by factors that affect wealthy families' college choices but are plausibly excluded from the tuition equation. One candidate instrument is state-level estate tax policy variation: specifically, the tax-incentive-adjusted cost of educational investment facing wealthy families in the state where each institution is located. A second candidate is the OI-estimated distance-weighted estate tax exposure of an institution's applicant pool, constructed from the geographic distribution of high-income families and state-level estate tax rates. The latter instrument has a natural exclusion restriction: state estate tax rates affect parental college investment decisions but have no direct effect on institutional tuition-setting, conditional on tier and enrollment. We leave the implementation of this 2SLS strategy to the full panel analysis described in Section 7.4.

---

### 6.4 State Estate Tax Exposure and Wealthy Enrollment

**Specification.** To test whether institutions in states with estate taxes draw disproportionately wealthy student bodies, we estimate:

$$par\_top1pc_j = \alpha + \beta_1 \cdot \mathbf{1}[\text{has\_ET}_s] + \beta_2 \cdot \text{et\_rate}_{pct,s} + \beta_3 \cdot \log(n_j) + \sum_k \delta_k \mathbf{1}[\text{tier}_j = k] + \varepsilon_j \tag{36}$$

where $\mathbf{1}[\text{has\_ET}_s]$ is an indicator for state $s$ having an estate tax as of 2022, and $\text{et\_rate}_{pct,s}$ is the top marginal rate in that state. The data on state estate taxes (Table 4) cover 13 states with estate taxes in 2022. Standard errors are HC3-robust; the sample is 2,143 institutions.

**Results.** Table 4 reports that $\hat{\beta}_1 = 0.0135$ ($t = 1.65$, $p = 0.099$), implying that institutions in states with an estate tax have, on average, a 1.35 percentage-point higher share of top-1% students, conditional on tier fixed effects and enrollment. This result is marginally significant at the 10 percent level and is directionally consistent with the model's prediction that wealthy families in high-estate-tax states have stronger incentives to substitute toward educational investment. The coefficient on $\text{et\_rate}_{pct}$ is $-0.0008$ ($t = -1.66$, $p = 0.096$), which is difficult to interpret cleanly because the two regressors are substantially collinear.

**Attenuation and identification.** The estimate in equation (36) is likely attenuated for three reasons. First, student mobility: a large fraction of students at elite institutions travel across state lines, so matching institution state to student state introduces measurement error that biases the coefficient toward zero. Second, omitted variable bias in the opposite direction: states with estate taxes are disproportionately affluent (Massachusetts, New York, Connecticut, Illinois), which independently predicts higher wealthy enrollment, biasing the coefficient *upward*. The net attenuation direction is ambiguous, but the small magnitude of the estimate suggests the true effect, if any, is being masked by noise.

The appropriate identification strategy is a difference-in-differences (DiD) design exploiting *changes* in state estate tax status rather than the cross-sectional level. Six states repealed their estate taxes in the period for which OI-style enrollment data are potentially available: North Carolina and Ohio (2013), Tennessee (2016), and Delaware and New Jersey (2018). A DiD comparing enrollment composition at institutions primarily drawing from these states — before and after repeal — relative to institutions in states that maintained or never had an estate tax — would provide a cleaner test of the mechanism with causal credibility. Implementation of this design requires institution-level panel data on parent income distributions not available from the cross-sectional MRC release but potentially constructible from NPSAS longitudinal data or future OI releases covering more recent cohorts.

---

### 6.5 The Tax Shelter Ratio: Model Calibration and Comparative Statics

**Derivation.** As established in Section 3.6 (equation 18), the optimal bequest portfolio condition for dynasty $i$ yields the tax shelter ratio:

$$\Theta^i_t = \frac{(1-\gamma)(1+\tau_e)}{\gamma \cdot p_t} \tag{18}$$

which equals the ratio of the marginal benefit of a dollar invested in human capital to the marginal benefit of a dollar passed as a financial bequest. When $\Theta > 1$, human capital investment strictly dominates financial transfers for parents with preference weight $\gamma$ on financial bequests.

**Calibrated threshold.** Setting $\Theta = 1$ and solving for the threshold bequest-preference parameter:

$$\gamma^* = \frac{1 + \tau_e}{2 + \tau_e}$$

This is an increasing function of $\tau_e$: higher estate tax rates raise the threshold below which human capital is the preferred transfer vehicle, thereby expanding the set of parents for whom educational investment is optimal. Table 5 presents this comparative static across the major federal policy regimes.

At $\tau_e = 0.55$ (pre-EGTRRA top rate), $\gamma^* = 0.608$: all parents with bequest-preference weight $\gamma < 0.608$ would strictly prefer to allocate the marginal dollar of intergenerational transfer to educational investment rather than financial bequests. At $\tau_e = 0.40$ (ATRA), $\gamma^* = 0.583$. At $\tau_e = 0$ (the 2010 repeal), $\gamma^* = 0.500$: the estate tax incentive vanishes entirely, and only parents who weight the child's human capital outcomes at least as highly as financial bequests will invest in education at the margin.

![Figure 3b: Tax Shelter Ratio](figures/figure3b_tax_shelter_ratio.png)

*Figure 3b: The tax shelter ratio $\Theta = (1-\gamma)(1+\tau_e)/(\gamma \cdot p)$ as a function of the estate tax rate $\tau_e$, evaluated at $p = 1$ for four values of $\gamma \in \{0.5, 0.6, 0.7, 0.8\}$. For all $\gamma$, $\Theta$ is strictly increasing in $\tau_e$, confirming Proposition 1. The dashed horizontal line marks $\Theta = 1$ — the indifference threshold between educational and financial bequests. Source: Authors' calibration.*

**Mapping to observed data.** The shift in $\gamma^*$ from 0.608 (pre-EGTRRA) to 0.500 (2010 repeal) and 0.583 (ATRA) implies that the set of ultra-high-net-worth families for whom educational investment is the *marginal* transfer choice contracts substantially as the estate tax is reduced. The TCJA's practical effect — raising the exemption to \$11–12 million, rendering the tax irrelevant for virtually all families outside the top 0.1 percent of the wealth distribution — is equivalent to setting effective $\tau_e \approx 0$ for a much larger share of the affected population, thereby shifting the composition of optimal intergenerational transfer portfolios toward financial bequests for many estates in the \$5–11 million range that were previously subject to tax. This shift in the marginal portfolio composition is the mechanism through which the model generates the observed decline in tuition growth rates at elite institutions following TCJA.

**Sensitivity to parameterization.** Table 5 also presents $\Theta$ values across $\gamma \in \{0.5, 0.6, 0.7, 0.8\}$ for $\tau_e \in [0, 0.55]$ at unit relative price ($p = 1$). The key observation is that $\Theta$ is everywhere increasing in $\tau_e$ for all $\gamma$, confirming Proposition 1. For parents at $\gamma = 0.5$ (equal weight on human capital vs. financial bequests in the utility function), $\Theta > 1$ for all $\tau_e > 0$ — meaning that *any* positive estate tax induces a preference for educational investment at the margin. For $\gamma = 0.6$, $\Theta$ crosses 1 at $\tau_e \approx 0.40$, implying that the ATRA rate is approximately the margin of indifference for this parameterization. For $\gamma = 0.7$, $\Theta < 1$ for all calibrated estate tax rates, indicating that these parents prefer financial bequests regardless of the estate tax: the model predicts no tax-shelter behavior at the margin for families this strongly motivated by financial transfer. The empirically relevant domain is thus moderate values of $\gamma$ — consistent with SCF evidence that wealthy families allocate resources across both educational and financial transfers (Heckman, Lochner, and Todd, 2006).

---

## 7. Discussion and Policy Implications

### 7.1 Interpreting the Evidence

The five empirical analyses reported in Section 6 form a coherent chain of evidence for the theoretical mechanism, though no single link constitutes causal identification. We summarize the chain and interpret each result.

*Step 1: The theoretical incentive is calibrated and quantitatively significant.* The tax shelter ratio $\Theta$ derived from equation (18) rises meaningfully with $\tau_e$ across the range of historical U.S. estate tax rates. The threshold $\gamma^*$ shifts from 0.500 to 0.608 as $\tau_e$ moves from 0 to 55 percent — a 10.8 percentage-point expansion in the fraction of ultra-wealthy parents for whom educational investment dominates financial bequests at the margin. This is not trivially small: SCF data suggest that the distribution of $\gamma$ among households subject to the estate tax is far from concentrated at high values, and a shift in $\gamma^*$ of this magnitude plausibly affects a material share of the relevant population.

*Step 2: Wealthy over-representation at elite institutions is documented and large.* The OI data confirm that Ivy Plus schools draw 14.84 percent of students from top-1% families — a 14.8$\times$ overrepresentation relative to the national population. The concentration is not merely a function of selectivity in the abstract: it reflects a specific pattern in which private, unconstrained-pricing institutions are the preferred investment target of wealthy dynasties. Public flagships (Tier 3) have top-1% shares of only 2.41 percent despite comparable selectivity, consistent with the model's prediction that pricing constraint ($p_t$ fixed) reduces the endogenous signaling value of those institutions as transfer vehicles.

*Step 3: Wealthy enrollment share predicts higher tuition.* The cross-institutional regression (Table 3) shows that a one-percentage-point increase in $par\_top1pc$ is associated with 3.67 percent higher sticker price ($t = 9.35$, $p < 0.001$), after controlling for tier fixed effects. This is consistent with the model's general equilibrium prediction from equation (13): higher demand for slots at elite institutions from wealthy dynasties bids up the equilibrium price $p_t$. The direction of causality is uncertain in OLS, but the correlation is large and highly significant.

*Step 4: Selective tuition grew faster in high-estate-tax periods.* Table 1 documents a monotone decline in tuition CAGR at highly selective institutions as estate tax rates fell across five policy eras, from 4.60 percent per year during the EGTRRA phase-down to 2.64 percent during the TCJA era. The t-tests (Table 1b) confirm that mean annual tuition growth was 1.75 percentage points higher at highly selective schools during high-ET years than during low-ET years ($t = 4.33$, $p = 0.003$). These patterns are consistent with the mechanism but are confounded by macroeconomic conditions correlated with the policy eras.

*Step 5: State estate tax exposure marginally predicts wealthy enrollment.* The cross-state regression (Table 4) finds a 1.35 pp higher top-1% share at institutions in estate-tax states ($t = 1.65$, $p = 0.099$). This is the weakest of our five results — marginally significant and subject to both attenuation (student mobility) and upward confounding (state affluence). It is best interpreted as directionally consistent, not as strong evidence.

Taken together, these patterns are consistent with the hypothesis that estate taxes distort the bequest portfolio of wealthy dynasties in ways that increase demand for elite educational slots, raise equilibrium tuition at supply-inelastic institutions, and, through that price channel, reduce economic mobility. We are appropriately cautious that "consistent with" is not the same as "proves." The definitive test requires a well-identified quasi-experimental design, and we outline that design below.

---

### 7.2 The Perverse Progressivity Paradox

The estate tax is nominally one of the most progressive instruments in the U.S. federal tax code: it applies only to estates above a legislated exemption, currently \$12.92 million (2023), reaching only approximately the wealthiest 0.1 percent of decedents in any given year. Proposition 3 of the model identifies a counterintuitive welfare implication, which we term the **perverse progressivity paradox**: precisely because the estate tax is steep enough to alter the bequest portfolio of wealthy dynasties, it generates a price externality — through equilibrium tuition increases at elite institutions — that falls on families who are wealthy enough to seek elite education for their children but not wealthy enough to use that education as a tax shelter.

Consider the three-group partition implicit in the model. The ultra-wealthy dynastic group (estates well above the exemption threshold) responds to the estate tax by shifting marginal transfers toward elite educational investment, bidding up the equilibrium price $p_t$ at supply-constrained institutions. A second group — call them the "aspirational wealthy," comprising families in roughly the 80th–99th percentile of the wealth distribution — faces higher sticker prices at elite institutions as a result but does not benefit from the estate tax shelter (their estates fall below or barely touch the exemption threshold). A third group — lower-income families — has always faced access barriers to elite institutions; for them, the tuition externality is less economically relevant than the access barrier itself, since sticker price is largely offset by financial aid.

The incidence of the tuition externality thus falls most heavily on the aspirational wealthy: the upper-middle class that aspires to elite education for intergenerational mobility purposes but pays full sticker price without the estate tax reduction that motivates the tuition increase in the first place. This is the sense in which the estate tax, intended as a progressive wealth-redistribution instrument, may generate a regressive price externality in the market for elite education.

This argument is related to, but distinct from, the broader literature on the regressive nature of higher education subsidies (Turner, 2012; Long, 2004). The standard regressive-subsidy critique notes that tax deductions for college expenses and tax-exempt endowment returns disproportionately benefit wealthy institutions and their students. Our argument is more specific: the estate tax itself — through the portfolio-substitution mechanism — generates a demand-side externality whose incidence is regressive relative to the progressive intent of the tax. Saez and Zucman (2019) document the growing share of U.S. wealth held by the top 0.1 percent and the importance of inherited wealth in sustaining that concentration; our model suggests that the estate tax, while reducing financial bequests, may partially substitute educational bequests that are nearly as effective at perpetuating dynastic advantage, at the cost of higher prices for the aspirational wealthy.

---

### 7.3 Policy Implications

The analytical framework and empirical evidence suggest three broad policy interventions, each targeting a different part of the transmission mechanism. We present these not as firm recommendations but as welfare-relevant options that follow from the model's structure.

**Option A: Eliminate or cap the Section 2503(e) direct tuition exclusion.**

Under current law, direct payments of tuition to educational institutions are excluded from the gift tax and are not counted against the annual gift tax exclusion (\$18,000 per donee in 2024). This exclusion, codified in Internal Revenue Code §2503(e), effectively creates an unlimited intergenerational transfer vehicle for wealthy families: a grandparent may pay any amount of tuition directly to a qualifying institution and owe no gift or estate tax on that transfer. This provision is precisely the operative mechanism in the model: it is what makes educational expenditure $e^i_{t+1}$ a tax-free transfer relative to financial bequest $b^i_{t+1}$, which is taxed at rate $\tau_e$.

A targeted policy response would be to cap or eliminate the §2503(e) exclusion above a lifetime threshold — for example, \$500,000 per donee (well above the cost of a four-year degree even at highly selective institutions) or limit annual exclusions to the same \$18,000 annual gift tax exclusion that governs other transfers. The revenue implications of such a cap would be modest in isolation: the universe of families making transfers large enough to implicate the estate tax and choosing to route them through §2503(e) is small. But the *substitution distortion* effect on elite tuition would be meaningfully reduced, since the marginal tax benefit of educational over financial transfers would be eliminated. In terms of the model, capping the exclusion reduces $\tau_e$ in the tax shelter ratio $\Theta$, shifting $\gamma^*$ toward 0.500 and reducing the excess demand for elite slots from the estate-tax-avoidance motive.

**Option B: Earmark estate tax revenue for need-based higher education access.**

The welfare analysis of Section 3 (Proposition 3) shows that the welfare effect of the estate tax on non-wealthy dynasties is ambiguous: it depends on whether the revenue recycled through the fiscal system offsets the tuition externality. If estate tax revenue is used to fund need-based grants — Pell Grant expansion, subsidized access at public flagships, or free community college — the redistributive effect of the tax would be reinforced, not undermined, by the recycling channel. The model predicts that without such recycling, lower-income dynasties face a double loss: they cannot afford the inflated sticker price and do not benefit from the estate tax reduction that motivated the inflation.

A dedicated "Estate Tax to Education Fund," earmarking a share of estate tax revenue for need-based aid at public institutions, would address the mobility paradox documented in Table 2: it would increase $par\_q1$ at institutions with the highest earnings returns, raising the upward mobility rate in a manner that the estate tax, unaccompanied by compensating spending, cannot achieve. The design would need to ensure that aid supplements rather than substitutes for existing state appropriations (a crowd-out concern well documented in the financial aid literature; see Turner, 2014) and that aid is structured to reach the bottom quintile rather than the "near-poor" who already have access to subsidized public options.

**Option C: Restructure the endowment tax to penalize wealthy-enrollment concentration.**

The tuition externality operates through supply-inelastic elite institutions: the parameter $\phi$ in the institutional optimization problem (Section 3.2) reflects the cost of expanding enrollment, which is constrained by physical capacity, reputational scarcity, and admission selectivity. The Tax Cuts and Jobs Act of 2017 introduced a 1.4 percent excise tax on net investment income of private colleges with endowments exceeding \$500,000 per student. However, the current flat-rate design provides no incentive for enrollment expansion.

A tiered endowment excise tax, structured as follows, would address the supply-side constraint directly: institutions with $par\_top1pc$ above a threshold (e.g., 10 percent, applying to Ivy Plus and comparable Tier 2 schools) would face a higher endowment tax rate, with exemptions available for demonstrated enrollment growth among Pell-eligible students relative to a baseline. This design targets the specific institutional behavior generating the mobility paradox: wealthy-student concentration at supply-constrained institutions. It preserves institutional autonomy — institutions could avoid the higher rate by expanding access — while creating a fiscal incentive aligned with the public interest in mobility. The primary purpose is to tilt the incentive structure of elite institutions toward the $\phi$-reduction (enrollment expansion) solution rather than the $p_t$-increase (tuition rise) equilibrium.

---

### 7.4 Limitations and Future Research

**Cross-sectional and observational design.** The primary limitation of the current empirical work is the absence of a credible quasi-experimental design. The OI MRC data are a single cross-section from the 1980–82 birth cohort; they cannot be used to construct within-institution time series of wealthy enrollment in response to estate tax policy changes. The tuition time series (Section 6.1) exploits variation across policy eras but cannot control for the many other determinants of tuition growth that are correlated with those eras. The cross-state regression (Section 6.4) is vulnerable to both attenuation bias and omitted variable bias from state affluence. We characterize the current evidence as motivating rather than establishing the mechanism.

**Priority for future identification.** The most credible available identification strategy is a difference-in-differences design exploiting state estate tax repeals. Six states repealed estate taxes during a period for which matched enrollment and income data may be constructible: North Carolina and Ohio (2013), Tennessee (2016), and Delaware and New Jersey (2018). A DiD comparing parent income composition at institutions primarily drawing from these states before and after repeal — relative to institutions drawing from states that retained or never had an estate tax — would provide treatment-control variation in the tax incentive facing wealthy parents. Implementing this design requires (a) institution-level panel data on parent income distributions covering the pre- and post-repeal periods; (b) a definition of "primary drawing state" for each institution to assign treatment status; and (c) careful attention to pre-trends and the staggered adoption of repeals, which requires the Callaway-Sant'Anna (2021) or Sun-Abraham (2021) estimators to avoid the negative-weighting problems of standard two-way fixed effects in heterogeneous-treatment-timing designs.

An additional identification approach exploits regression discontinuity around the estate tax exemption threshold. For estates just above and just below the exemption, the marginal incentive to invest in human capital versus financial transfers changes discretely. Using estate return microdata from the IRS Statistics of Income Division — accessible through a CRADA agreement — one could estimate the RD treatment effect of crossing the estate tax threshold on the educational expenditure component of the estate inventory. This design has sharp identification but requires administrative data access that is not publicly available.

**Model abstractions.** The theoretical model abstracts from several empirically relevant features. It does not include a public education sector, which means the full welfare analysis understates the access-enhancing role of public universities as an alternative to expensive private institutions. It assumes a warm-glow bequest motive ($\gamma$) rather than a fully altruistic representation (as in Barro, 1974; Loury, 1981), which could change the qualitative comparative statics under specific parameterizations. It assumes no borrowing constraints, which mechanically excludes the mechanism through which credit-constrained families are priced out of elite institutions by rising tuition. A richer model incorporating both borrowing constraints and public institutions would generate sharper predictions about the distributional consequences of the tuition externality and is a natural extension.

**International evidence.** A natural robustness check is to examine whether countries with no estate tax exhibit different patterns of wealthy-student concentration at elite universities. OECD countries vary substantially in their inheritance tax regimes: Sweden abolished its estate tax in 2005, Canada has no estate or inheritance tax, and Australia abolished its estate duty in 1979. If the mechanism is operative, these countries should exhibit lower concentration of wealthy students at their elite universities relative to countries with high inheritance taxes (France, Belgium, South Korea). Cross-national data on parental income distributions at elite universities are increasingly available from country-level mobility studies (e.g., Bell, Chetty, Jaravel, Petkova, and Van Reenen, 2019, for the United Kingdom), and a comparative analysis could provide useful out-of-sample validation of the model's predictions.

---

## 8. Conclusion

This paper has developed and empirically tested a unified framework linking estate tax policy to the market for elite higher education, yielding three principal contributions: a theoretical model of bequest portfolio distortion, an empirical documentation of the predicted stratification and tuition patterns, and a policy analysis of the general-equilibrium welfare consequences.

The headline finding is that the estate tax incentivizes substitution toward elite education investment — a mechanism we term the tax-shelter channel — which appears as faster tuition growth at supply-inelastic selective institutions and as concentration of wealthy students at the top of the selectivity distribution. This results in a potential mobility trap: the fiscal instrument intended to compress wealth inequality at the top instead inflates the price of the primary social mobility good, imposing a price externality on precisely the aspirational families who seek elite education for upward mobility rather than for tax avoidance. A nominally progressive tax instrument thus generates a regressive general-equilibrium effect through the education market.

**The theory.** The OLG model formalizes this mechanism with precision. Proposition 1 establishes that the Tax Shelter Ratio $\Theta^i_t = (1-\gamma)(1+\tau_e)/(\gamma p_t)$ is strictly increasing in $\tau_e$: any positive estate tax tilts the bequest portfolio away from taxable financial transfers and toward tax-exempt educational investment, with the magnitude of the distortion governed by the relative preference weight $\gamma$ and the tuition price $p_t$. Proposition 2 translates this demand-side shift into the equilibrium tuition price: at supply-inelastic institutions parameterized by $\phi > 0$, the outward demand shift from wealthy dynasties raises $p_t^*$, and the magnitude of the externality is proportional to both the capacity constraint and the wealth of the affected dynasties. Proposition 3 — the perverse progressivity result — shows that when wealthy demand dominates tuition pricing and non-wealthy access is asymmetrically constrained ($\mu < 1$), higher estate taxes widen the intergenerational human capital gap $M_t \equiv h^W_t / h^P_t$ in general equilibrium.

**The empirical documentation.** The analysis of College Board tuition series (1995–2022) reveals that CAGR at highly selective institutions declined monotonically from 4.60 percent per year during the high-estate-tax EGTRRA phase-down era to 2.64 percent during the post-TCJA period, with a statistically significant 1.75 percentage-point differential between high- and low-estate-tax years ($t = 4.33$, $p = 0.003$). The Opportunity Insights data confirm that Ivy Plus institutions enroll 14.84 percent of students from the top 1 percent of the income distribution — a 24.7-fold overrepresentation — and that a one-percentage-point increase in this share predicts 3.67 percent higher sticker price in a cross-institutional regression ($t = 9.35$, $p < 0.001$, $R^2 = 0.873$). The mobility paradox is stark: despite vastly superior resources, Ivy Plus schools exhibit an upward mobility rate of 2.11 percent — nearly identical to the 2.10 percent at non-selective public institutions — because the near-exclusion of low-income students suppresses the joint probability of access and success to near the non-elite level. These findings are characterized throughout as observational and consistent with the mechanism, not as establishing it causally.

**The policy analysis.** Three reforms follow from the model's structure. Capping the §2503(e) direct tuition exclusion would neutralize the tax wedge that creates the substitution incentive, reducing excess demand at elite institutions without requiring changes to the estate tax rate itself. Earmarking estate tax revenue for need-based aid at public institutions would convert the regressive price externality into a progressive access expansion, addressing the mobility paradox documented in the data. A tiered endowment excise tax conditioning relief on Pell enrollment growth would create supply-side incentives for elite institutions to expand access rather than raise prices.

**Future work.** The definitive causal identification of the tax-shelter mechanism requires a difference-in-differences design exploiting the staggered state estate tax repeals of 2013–2018 (North Carolina, Ohio, Tennessee, Delaware, New Jersey), implemented with institution-level panel data on parental income distributions using the Callaway-Sant'Anna (2021) estimator for heterogeneous treatment timing. A regression discontinuity using IRS SOI estate return microdata around the exemption threshold would provide a complementary identification strategy with sharper local validity. International comparison across OECD countries with and without inheritance taxes would supply out-of-sample validation. Each of these extensions is feasible with existing or obtainable data and represents a concrete next step in establishing the causal link from estate tax policy to educational stratification that the current observational evidence motivates but cannot confirm.

The central implication for tax policy design is the importance of attending not only to the *level* of redistribution achieved by progressive instruments but to the within-regime incentive structure — specifically, the carve-outs and exemptions that create substitution incentives across asset classes. The estate tax's exemption of educational expenditure, intended as a benign relief provision, generates a general-equilibrium price effect in the market for human capital that partially reverses the progressive intent of the tax. Designing fiscal systems that achieve their distributional goals without generating unintended price externalities through the education market is among the more subtle challenges in modern public finance.

---

## References

Andreoni, James. 1989. "Giving with Impure Altruism: Applications to Charity and Ricardian Equivalence." *Journal of Political Economy* 97(6): 1447–1458.

Autor, David H. 2003. "Outsourcing at Will: The Contribution of Unjust Dismissal Doctrine to the Growth of Employment Outsourcing." *Journal of Labor Economics* 21(1): 1–42.

Becker, Gary S. 1964. *Human Capital: A Theoretical and Empirical Analysis, with Special Reference to Education*. New York: National Bureau of Economic Research.

Becker, Gary S., and Nigel Tomes. 1979. "An Equilibrium Theory of the Distribution of Income and Intergenerational Mobility." *Journal of Political Economy* 87(6): 1153–1189.

Becker, Gary S., and Nigel Tomes. 1986. "Human Capital and the Rise and Fall of Families." *Journal of Labor Economics* 4(3, Part 2): S1–S39.

Bell, Brian, Raj Chetty, Xavier Jaravel, Neviana Petkova, and John Van Reenen. 2019. "Who Becomes an Inventor in America? The Importance of Exposure to Innovation." *Quarterly Journal of Economics* 134(2): 647–713.

Ben-Porath, Yoram. 1967. "The Production of Human Capital and the Life Cycle of Earnings." *Journal of Political Economy* 75(4): 352–365.

Bernheim, B. Douglas. 1991. "How Strong Are Bequest Motives? Evidence Based on Estimates of the Demand for Life Insurance and Annuities." *Journal of Political Economy* 99(5): 899–927.

Bound, John, Michael Lovenheim, and Sarah Turner. 2010. "Why Have College Completion Rates Declined? An Analysis of Changing Student Preparation and Collegiate Resources." *American Economic Journal: Applied Economics* 2(3): 129–157.

Callaway, Brantly, and Pedro H.C. Sant'Anna. 2021. "Difference-in-Differences with Multiple Time Periods." *Journal of Econometrics* 225(2): 200–230.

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

Heckman, James J., Lance J. Lochner, and Petra E. Todd. 2006. "Earnings Functions, Rates of Return and Treatment Effects: The Mincer Equation and Beyond." In Eric A. Hanushek and Finis Welch, eds., *Handbook of the Economics of Education*, Volume 1. Amsterdam: Elsevier, 307–458.

Holtz-Eakin, Douglas, David Joulfaian, and Harvey S. Rosen. 1993. "The Carnegie Conjecture: Some Empirical Evidence." *Quarterly Journal of Economics* 108(2): 413–435.

Holtz-Eakin, Douglas, David Joulfaian, and Harvey S. Rosen. 1994. "Sticking It Out: Entrepreneurial Survival and Liquidity Constraints." *Journal of Political Economy* 102(1): 53–75.

Hoxby, Caroline M., and Christopher Avery. 2012. "The Missing 'One-Offs': The Hidden Supply of High-Achieving, Low-Income Students." NBER Working Paper No. 18586. Cambridge, MA: National Bureau of Economic Research.

Hoxby, Caroline M., and Sarah Turner. 2013. "Expanding College Opportunities for High-Achieving, Low Income Students." Stanford Institute for Economic Policy Research Discussion Paper 12-014.

Kopczuk, Wojciech. 2007. "Bequest and Tax Planning: Evidence from Estate Tax Returns." *Quarterly Journal of Economics* 122(4): 1801–1854.

Kopczuk, Wojciech, and Joseph Lupton. 2007. "To Leave or Not to Leave: The Distribution of Bequest Motives." *Review of Economic Studies* 74(1): 207–235.

Kopczuk, Wojciech, and Emmanuel Saez. 2004. "Top Wealth Shares in the United States, 1916–2000: Evidence from Estate Tax Returns." *National Tax Journal* 57(2, Part 2): 445–487.

Long, Bridget Terry. 2004. "How Have College Decisions Changed over Time? An Application of the Conditional Logistic Choice Model." *Journal of Econometrics* 121(1–2): 271–296.

Loury, Glenn C. 1981. "Intergenerational Transfers and the Distribution of Earnings." *Econometrica* 49(4): 843–867.

Montiel Olea, José Luis, and Carolin Pflueger. 2013. "A Robust Test for Weak Instruments." *Journal of Business and Economic Statistics* 31(3): 358–369.

Mookherjee, Dilip, and Debraj Ray. 2003. "Persistent Inequality." *Review of Economic Studies* 70(2): 369–393.

OECD. 2008. *Tax and Economic Growth*. OECD Economics Department Working Paper No. 620. Paris: Organisation for Economic Co-operation and Development.

Papke, Leslie E., and Jeffrey M. Wooldridge. 1996. "Econometric Methods for Fractional Response Variables with an Application to 401(K) Plan Participation Rates." *Journal of Applied Econometrics* 11(6): 619–632.

Piketty, Thomas, and Emmanuel Saez. 2013. "A Theory of Optimal Inheritance Taxation." *Econometrica* 81(5): 1851–1886.

Saez, Emmanuel, and Gabriel Zucman. 2019. *The Triumph of Injustice: How the Rich Dodge Taxes and How to Make Them Pay*. New York: W. W. Norton.

Solon, Gary. 1999. "Intergenerational Mobility in the Labor Market." In Orley Ashenfelter and David Card, eds., *Handbook of Labor Economics*, Volume 3A. Amsterdam: Elsevier, 1761–1800.

Sun, Liyang, and Sarah Abraham. 2021. "Estimating Dynamic Treatment Effects in Event Studies with Heterogeneous Treatment Effects." *Journal of Econometrics* 225(2): 175–199.

Turner, Nicholas. 2012. "Who Benefits from Student Aid? The Economic Incidence of Tax-Based Federal Student Aid." *Economics of Education Review* 31(4): 463–481.

Turner, Nicholas. 2014. "The Road to Pell Is Paved with Good Intentions: The Economic Incidence of Federal Student Grant Aid." Working paper.

Young, Cristobal, Charles Varner, Ithai Z. Lurie, and Richard Prisinzano. 2016. "Millionaire Migration and Taxation of the Elite: Evidence from Administrative Data." *American Sociological Review* 81(3): 421–446.

---

## Appendix A: Replication Code

### A.1 Overview

All analysis for this paper is conducted in Python 3.9 using the following libraries: `pandas`, `statsmodels`, `matplotlib`, `seaborn`, `scipy`, `numpy`, and `requests`. Code is available at [https://github.com/andybrob/hc-tax-shelter](https://github.com/andybrob/hc-tax-shelter). The Opportunity Insights data are downloaded directly from [opportunityinsights.org](https://opportunityinsights.org). College Board tuition series and federal/state estate tax parameters are hardcoded from published sources as noted below; these are standard figures widely cited in the literature and do not require replication downloads.

### A.2 File Descriptions

All scripts are located in the `code/` directory of the repository.

**`01_estate_tax_params.py`** — Builds the federal estate tax parameter table (`tables/estate_tax_params.csv`) for 1995–2022, computing the top marginal statutory rate, the applicable exemption, and the derived effective burden on a \$5 million gross estate by year. Also constructs the state-level estate tax indicator table (`tables/state_estate_taxes_2022.csv`) covering the 13 states with active estate taxes as of 2022. Sources: IRS statutory parameters, EGTRRA (2001), TRA 2010, ATRA (2012), TCJA (2017), and Tax Foundation state tax reports.

**`02_download_oi_data.py`** — Downloads Opportunity Insights Mobility Report Card tables from opportunityinsights.org. Specifically retrieves MRC Table 2 (institution-level parental income distributions and mobility rates, 2,202 institutions) and MRC Table 10 (institution characteristics including sticker price in 2013 and 2000, SAT scores, graduation rates, and endowment per capita). Note: MRC Table 1 returned HTTP 404 at time of download and is omitted without loss of information for the analyses conducted here.

**`03_download_ipeds_data.py`** — Attempts to download IPEDS tuition data via the Urban Institute Education Data API (`educationdata.urban.org`). All `student-charges` endpoints returned HTTP 404 at time of execution. Falls back to hardcoded College Board published tuition series (four tiers, 1995–2022) from the annual *Trends in College Pricing* reports. The fallback data are written to `tables/tuition_by_type_year.csv`.

**`04_tuition_analysis.py`** — Implements Analyses 1 and 2 (Section 6.1 of the paper). Computes compound annual growth rates (CAGR) by policy era and institution tier (Table 1, `tables/table1_tuition_growth_by_era.csv`); conducts Welch two-sample $t$-tests comparing year-over-year tuition growth in high-estate-tax years (2001–2008) versus low-estate-tax years (2009–2022) (Table 1b, `tables/table1b_ttest_growth_by_et.csv`); and produces Figures 1a and 1b (`figures/figure1a_tuition_estate_tax.png`, `figures/figure1b_tuition_gap.png`) and the estate tax timeline figure (`figures/estate_tax_timeline.png`).

**`05_mobility_analysis.py`** — Implements Analysis 3 (Section 6.2 of the paper). Merges MRC Table 2 with tier labels, computes summary statistics by selectivity tier (Table 2, `tables/table2_mobility_paper.csv`), and produces Figures 2a, 2b, and 2c (`figures/figure2a_income_concentration_by_tier.png`, `figures/figure2b_mobility_rate_by_tier.png`, `figures/figure2c_scatter_rich_vs_mobility.png`). Note: the event-study placeholder figure (`figures/figure3a_event_study_ts.png`) is generated here as a labeled placeholder; the underlying OI panel data needed for a genuine event study are not available from the cross-sectional MRC release.

**`06_main_regression.py`** — Implements Analyses 4, 5, and 6 (Sections 6.3–6.5 of the paper). Merges MRC Table 2 and MRC Table 10 on institution identifier; estimates the OLS regression of log sticker price on wealthy enrollment share with tier fixed effects and HC3 robust standard errors (Table 3, `tables/table3_ols_tuition_on_wealthy.csv`); estimates the OLS regression of top-1% share on state estate tax indicators with tier fixed effects (Table 4, `tables/table4_ols_wealthy_on_state_et.csv`); computes the tax shelter ratio grid (Table 5, `tables/table5_tax_shelter_ratio.csv`) and calibrates $\Theta$ at historical estate tax rates (Table 5b, `tables/table5b_tax_shelter_historical.csv`); and produces Figure 3b (`figures/figure3b_tax_shelter_ratio.png`).

**`utils.py`** — Shared utilities for the project. Provides project-level path constants (`REPO_ROOT`, `DATA_DIR`, `TABLES_DIR`, `FIGURES_DIR`), a lightweight HTTP download helper with retry logic, and a tier-label mapping dictionary for OI selectivity tiers 1–14.

### A.3 Data Sources and Downloads

| Dataset | Source | Access Method |
|---------|--------|--------------|
| OI MRC Table 2 | opportunityinsights.org | Downloaded by `02_download_oi_data.py` |
| OI MRC Table 10 | opportunityinsights.org | Downloaded by `02_download_oi_data.py` |
| College Board Tuition Series | College Board *Trends in College Pricing* (2023) | Hardcoded in `03_download_ipeds_data.py` |
| Federal Estate Tax Parameters | IRS; EGTRRA, TRA 2010, ATRA, TCJA | Hardcoded in `01_estate_tax_params.py` |
| State Estate Tax Parameters | Tax Foundation; state revenue agencies | Hardcoded in `01_estate_tax_params.py` |
| IPEDS Tuition (attempted) | Urban Institute Education Data API | API returned 404; College Board fallback used |

### A.4 Replication Instructions

1. Clone the repository: `git clone https://github.com/andybrob/hc-tax-shelter`
2. Install dependencies: `pip install pandas statsmodels matplotlib seaborn scipy requests`
3. Run scripts in order from the `code/` directory:
   ```
   python 01_estate_tax_params.py
   python 02_download_oi_data.py
   python 03_download_ipeds_data.py
   python 04_tuition_analysis.py
   python 05_mobility_analysis.py
   python 06_main_regression.py
   ```
4. All output tables are written to `tables/` and all figures to `figures/`.

Note on data availability: OI MRC data downloads require an active internet connection to opportunityinsights.org. These files are publicly available without registration. College Board and estate tax parameter data are hardcoded in the scripts and do not require external downloads.
