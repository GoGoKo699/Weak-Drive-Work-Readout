# Project understanding map

The 30 milestones follow the science from qubit energy and measurement to a collective receiver with quantified copy cost. The first 12 connect the physical and mathematical prerequisites into one operational question. The remaining 18 develop the lower bound, the work receivers and the additional positivity constraints that arise when both energy labels must be returned. The [Watrous bridge](WATROUS_BRIDGE.md) gives the chapter-level reading route and a complete example.

| Phase | Milestones | Connection established |
|---|---|---|
| Background | [M01](#m01-energy-and-work-labels)–[M06](#m06-the-two-nonzero-effects) | From energy differences to the two measurement targets |
| Background | [M07](#m07-trace-norm-and-operator-norm)–[M12](#m12-the-full-operational-task) | Norms, permutation symmetry and spin layers for the complete model |
| Results | [M13](#m13-identifying-the-averaged-mean-operator)–[M16](#m16-finite-copy-feasibility-at-half-mixing) | Positivity, a random-walk spectrum and finite-copy feasibility |
| Results | [M17](#m17-building-signed-effects-from-squares)–[M24](#m24-a-streaming-measurement-route) | The square and spin receivers and their resource guarantees |
| Results | [M25](#m25-exact-finite-copy-feasibility)–[M30](#m30-the-complete-measurement-result) | Finite feasibility, joint records and the common copy limit |

## Background and preliminaries

### M01 Energy and work labels

**Central question.** What does one work label represent?

**Understanding target.** Fix the energy gap as the unit and interpret the labels −1, 0 and +1 as energy differences of one driven qubit. Explain why 00 and 11 give the same zero label for a cyclic drive and why a pair of bits distinguishes them.

**Dependencies.** None.

**Conceptual connection.** Use the three reported values to specify which statistics the receiver is asked to match.

**Sources.** [Work model](../science/model.md).

### M02 A known drive and its flip probability

**Central question.** Which aspects of the drive are supplied?

**Understanding target.** Recover the flip probability from the squared off-diagonal amplitude of the known unitary and explain why its coherent contribution has size proportional to the amplitude at small flip probability.

**Dependencies.** [M01](#m01-energy-and-work-labels).

**Conceptual connection.** Connect the difference between amplitude and probability to the small parameter in the resource law.

**Sources.** [Work model](../science/model.md).

### M03 Independent copies of one unknown state

**Central question.** What state reaches the receiver in one run?

**Understanding target.** Describe the unknown qubit by its energy populations and coherence, and interpret its tensor power as independent copies with the same state.

**Dependencies.** [M01](#m01-energy-and-work-labels).

**Conceptual connection.** Show what goes wrong with the product-state formulas if successive preparations are correlated.

**Sources.** [Work model](../science/model.md) · [Anchor sections](WATROUS_BRIDGE.md#the-source-and-reading-route).

### M04 The two-point work law

**Central question.** What does standard energy readout give on a diagonal input?

**Understanding target.** Recover the two signed work probabilities and the zero-work probability from the populations and the flip probability.

**Dependencies.** [M01](#m01-energy-and-work-labels), [M02](#m02-a-known-drive-and-its-flip-probability), [M03](#m03-independent-copies-of-one-unknown-state).

**Conceptual connection.** Distinguish the dependence on the known drive from dependence on the unknown populations.

**Sources.** [Work model](../science/model.md) · [Worked example](WATROUS_BRIDGE.md#worked-example-two-preparations-at-half-mixing).

### M05 The undisturbed mean

**Central question.** What does the drive do to expected energy before a measurement is inserted?

**Understanding target.** Use the Heisenberg energy difference to retain the coherent Pauli term. Explain why inputs with the same initial energy populations can produce different mean work.

**Dependencies.** [M02](#m02-a-known-drive-and-its-flip-probability), [M03](#m03-independent-copies-of-one-unknown-state), [M04](#m04-the-two-point-work-law).

**Conceptual connection.** Compare a coherent and a mixed state with identical populations in the worked example.

**Sources.** [Work model](../science/model.md) · [Worked example](WATROUS_BRIDGE.md#worked-example-two-preparations-at-half-mixing).

### M06 The two nonzero effects

**Central question.** What constraints does an ordinary work distribution place on a measurement?

**Understanding target.** Express the three probabilities by positive effects with identity sum. Identify their difference as the work mean operator and their sum as the probability of a nonzero report.

**Dependencies.** [M03](#m03-independent-copies-of-one-unknown-state), [M04](#m04-the-two-point-work-law), [M05](#m05-the-undisturbed-mean).

**Conceptual connection.** Explain how an estimator of only the mean can violate calibration of the full work distribution.

**Sources.** [Work model](../science/model.md) · [Anchor sections](WATROUS_BRIDGE.md#the-source-and-reading-route).

### M07 Trace norm and operator norm

**Central question.** Which norm measures each positivity cost?

**Understanding target.** Read the trace norm of a Hermitian operator as the sum of absolute eigenvalues and the operator norm as their maximum.

**Dependencies.** [M06](#m06-the-two-nonzero-effects).

**Conceptual connection.** Connect normalized trace to a maximally mixed input and the operator norm of a positive effect to its largest possible probability.

**Sources.** [Copy converse](../science/converse.md) · [Anchor sections](WATROUS_BRIDGE.md#the-source-and-reading-route).

### M08 Permutation averaging

**Central question.** Why can a collective receiver be chosen invariant under copy permutations?

**Understanding target.** Average each effect over permutations, preserving positivity, normalization and every probability on identical product inputs.

**Dependencies.** [M03](#m03-independent-copies-of-one-unknown-state), [M06](#m06-the-two-nonzero-effects).

**Conceptual connection.** Separate invariance of an operator from restriction to the totally symmetric subspace.

**Sources.** [Copy converse](../science/converse.md) · [Anchor sections](WATROUS_BRIDGE.md#the-source-and-reading-route).

### M09 Pauli orbit polynomials

**Central question.** How do operator coefficients appear in product-state probabilities?

**Understanding target.** Group Pauli strings by counts of each nonidentity Pauli and use independent copies to evaluate each orbit as a single Bloch monomial.

**Dependencies.** [M03](#m03-independent-copies-of-one-unknown-state), [M08](#m08-permutation-averaging).

**Conceptual connection.** Explain why values on the open Bloch ball determine the whole invariant operator.

**Sources.** [Copy converse](../science/converse.md) · [Anchor sections](WATROUS_BRIDGE.md#the-source-and-reading-route).

### M10 Spin sectors and magnetic levels

**Central question.** Where do the invariant operators act?

**Understanding target.** Distinguish the total spin label, the magnetic level within a spin, and the multiplicity of that spin. Identify the action of a collective ladder operator.

**Dependencies.** [M08](#m08-permutation-averaging).

**Conceptual connection.** Relate magnetization to an energy count while retaining the different spin sectors that share that count.

**Sources.** [Spin-block program](../science/spin_program.md) · [Receiver constructions](../science/receivers.md).

### M11 Calibration across one energy layer

**Central question.** What does a diagonal product input constrain within a fixed energy count?

**Understanding target.** Use the binomial weight of an energy population to see that exact calibration fixes the conditional average over total spin in each energy layer.

**Dependencies.** [M04](#m04-the-two-point-work-law), [M08](#m08-permutation-averaging), [M10](#m10-spin-sectors-and-magnetic-levels).

**Conceptual connection.** Track how spin multiplicity determines the averaging weights. Use the one-excitation two-copy layer as a check.

**Sources.** [Spin-block program](../science/spin_program.md) · [Spin-layer example](WATROUS_BRIDGE.md#from-positive-matrices-to-a-receiver).

### M12 The full operational task

**Central question.** Which promises and metrics define the resource question?

**Understanding target.** State the known drive, independent preparation promise and copy cost. Give the exact mean and diagonal TPM requirements for three work values. Then specify the joint TPM table and two marginal requirements for a pair of bits.

**Dependencies.** [M02](#m02-a-known-drive-and-its-flip-probability), [M05](#m05-the-undisturbed-mean), [M06](#m06-the-two-nonzero-effects), [M11](#m11-calibration-across-one-energy-layer).

**Conceptual connection.** Explain why exactness of the mean, frequency of nonzero reports, and recovery of separate energies are distinct guarantees.

**Sources.** [Work model](../science/model.md) · [Watrous bridge](WATROUS_BRIDGE.md).

## Results and their interpretation

### M13 Identifying the averaged mean operator

**Central question.** Why does exactness of the mean fix a specific matrix?

**Understanding target.** Apply Pauli orbit uniqueness after permutation averaging to equate the mean effect to the empirical average of the one-copy work operator.

**Dependencies.** [M06](#m06-the-two-nonzero-effects), [M08](#m08-permutation-averaging), [M09](#m09-pauli-orbit-polynomials), [M12](#m12-the-full-operational-task).

**Conceptual connection.** Use all unknown-state inputs to turn a probability-law statement into an operator equality.

**Sources.** [Copy converse](../science/converse.md).

### M14 Using the mixed-state calibration budget

**Central question.** How can the easiest diagonal input force a lower bound?

**Understanding target.** Apply exact calibration at the maximally mixed state and bound the trace norm of the mean by the traces of the two positive effects.

**Dependencies.** [M07](#m07-trace-norm-and-operator-norm), [M12](#m12-the-full-operational-task), [M13](#m13-identifying-the-averaged-mean-operator).

**Conceptual connection.** Show how the two signed effects spend a shared positive probability budget even when their signed mean is zero.

**Sources.** [Copy converse](../science/converse.md).

### M15 A random walk in the spectrum

**Central question.** How does copy count enter the trace norm?

**Understanding target.** Diagonalize the one-copy mean operator and recognize the normalized list of eigenvalues of its empirical average as a scaled fair-sign random walk.

**Dependencies.** [M02](#m02-a-known-drive-and-its-flip-probability), [M07](#m07-trace-norm-and-operator-norm), [M13](#m13-identifying-the-averaged-mean-operator), [M14](#m14-using-the-mixed-state-calibration-budget).

**Conceptual connection.** Connect the average absolute walk displacement to an exact binomial condition and then to an inverse-probability necessity bound.

**Sources.** [Copy converse](../science/converse.md).

### M16 Finite-copy feasibility at half mixing

**Central question.** What can two independent energy readings accomplish at a particular drive?

**Understanding target.** Compute the worked example and trace the different outcomes on coherent and diagonal states. Connect that point to the triplet–singlet constraints for two copies.

**Dependencies.** [M04](#m04-the-two-point-work-law), [M05](#m05-the-undisturbed-mean), [M11](#m11-calibration-across-one-energy-layer), [M15](#m15-a-random-walk-in-the-spectrum).

**Conceptual connection.** Differentiate an explicit feasible point from the full two-copy feasibility window and from the asymptotic weak-drive regime.

**Sources.** [Worked example](WATROUS_BRIDGE.md#worked-example-two-preparations-at-half-mixing) · [Spin-block program](../science/spin_program.md).

### M17 Building signed effects from squares

**Central question.** How can a positive construction supply a prescribed off-diagonal mean?

**Understanding target.** Expand the squares of the collective raising or lowering operators with energy-count terms and use their commutators to obtain the required difference.

**Dependencies.** [M06](#m06-the-two-nonzero-effects), [M10](#m10-spin-sectors-and-magnetic-levels), [M13](#m13-identifying-the-averaged-mean-operator).

**Conceptual connection.** Identify how the sign of each interference term fixes the coherent response without sacrificing positivity.

**Sources.** [Receiver constructions](../science/receivers.md).

### M18 Completing the three-outcome measurement

**Central question.** When can unused probability be assigned to work zero?

**Understanding target.** Show why the norm of the sum of the two signed effects must be at most one, and understand how the square receiver’s norm bound yields a feasible copy count.

**Dependencies.** [M07](#m07-trace-norm-and-operator-norm), [M15](#m15-a-random-walk-in-the-spectrum), [M17](#m17-building-signed-effects-from-squares).

**Conceptual connection.** Keep positivity of the individual effects and completeness of the whole POVM as separate steps.

**Sources.** [Receiver constructions](../science/receivers.md).

### M19 Nonzero reports as the drive vanishes

**Central question.** What does the outcome law do near an identity drive?

**Understanding target.** Relate the probability of a nonzero report to the sum of positive effects. Use the maximum-mean input to obtain a necessary scale for the worst-case probability.

**Dependencies.** [M05](#m05-the-undisturbed-mean), [M06](#m06-the-two-nonzero-effects), [M13](#m13-identifying-the-averaged-mean-operator), [M18](#m18-completing-the-three-outcome-measurement).

**Conceptual connection.** Understand why exact mean recovery does not alone guarantee a vanishing frequency of nonzero reports.

**Sources.** [Receiver constructions](../science/receivers.md).

### M20 Positive effects on adjacent spin levels

**Central question.** How can a rank-one bond realize a single coherent matrix element?

**Understanding target.** Inspect the sum and difference of two neighboring magnetic states. Use a positive rank-one effect with the corresponding sign in the appropriate work outcome.

**Dependencies.** [M10](#m10-spin-sectors-and-magnetic-levels), [M13](#m13-identifying-the-averaged-mean-operator), [M17](#m17-building-signed-effects-from-squares), [M19](#m19-nonzero-reports-as-the-drive-vanishes).

**Conceptual connection.** Calculate the diagonal cost that accompanies each off-diagonal contribution.

**Sources.** [Receiver constructions](../science/receivers.md).

### M21 Filling the diagonal calibration budget

**Central question.** How can a receiver adjust diagonal entries while preserving its mean?

**Understanding target.** Use a common shift for the signed effects at a given spin and magnetic level so their difference is unchanged. Center that shift by subtracting its fixed-energy-layer average.

**Dependencies.** [M11](#m11-calibration-across-one-energy-layer), [M13](#m13-identifying-the-averaged-mean-operator), [M20](#m20-positive-effects-on-adjacent-spin-levels).

**Conceptual connection.** Explain how positivity of the diagonal additions reduces to the sign of one layer average.

**Sources.** [Receiver constructions](../science/receivers.md) · [Spin-block program](../science/spin_program.md).

### M22 Central and outer energy layers

**Central question.** Why do different energy layers call for different estimates?

**Understanding target.** Use the available budget and the second-moment ladder bound in the central layers. Use the spin-multiplicity tail in outer layers where one sign has little budget.

**Dependencies.** [M10](#m10-spin-sectors-and-magnetic-levels), [M11](#m11-calibration-across-one-energy-layer), [M21](#m21-filling-the-diagonal-calibration-budget).

**Conceptual connection.** Track the minority-sign budget at the edges, including the extreme layers where it is zero.

**Sources.** [Receiver constructions](../science/receivers.md).

### M23 Normalization and the optimal reporting exponent

**Central question.** Why does the spin receiver have a uniformly vanishing output rate?

**Understanding target.** Combine the bond and filler bounds in the norm of the total nonzero effect. Compare that bound with the maximum-mean-input lower bound.

**Dependencies.** [M07](#m07-trace-norm-and-operator-norm), [M19](#m19-nonzero-reports-as-the-drive-vanishes), [M20](#m20-positive-effects-on-adjacent-spin-levels), [M22](#m22-central-and-outer-energy-layers).

**Conceptual connection.** Join matching reporting exponents with the inverse-probability copy order and keep the two resource statements explicit.

**Sources.** [Receiver constructions](../science/receivers.md).

### M24 A streaming measurement route

**Central question.** How can the collective receiver be organized without storing the entire input block?

**Understanding target.** Follow the spin update as each copy arrives, retain the active spin register, and use the final adjacent-level measurement and diagonal sampling to emit a label.

**Dependencies.** [M10](#m10-spin-sectors-and-magnetic-levels), [M20](#m20-positive-effects-on-adjacent-spin-levels), [M21](#m21-filling-the-diagonal-calibration-budget), [M23](#m23-normalization-and-the-optimal-reporting-exponent).

**Conceptual connection.** Relate the spin-space dimension to persistent quantum memory in the ideal model. Distinguish that memory accounting from circuit synthesis precision.

**Sources.** [Receiver constructions](../science/receivers.md).

### M25 Exact finite-copy feasibility

**Central question.** How can all admissible collective measurements at a chosen copy count be represented?

**Understanding target.** Translate the invariant positive effects, prescribed difference and layer calibration into a spin-block semidefinite feasibility problem.

**Dependencies.** [M11](#m11-calibration-across-one-energy-layer), [M13](#m13-identifying-the-averaged-mean-operator), [M20](#m20-positive-effects-on-adjacent-spin-levels), [M21](#m21-filling-the-diagonal-calibration-budget).

**Conceptual connection.** Distinguish the exact finite optimization formulation from a particular sufficient construction.

**Sources.** [Spin-block program](../science/spin_program.md) · [Anchor sections](WATROUS_BRIDGE.md#the-source-and-reading-route).

### M26 Feasibility evidence and converse certificates

**Central question.** What makes a finite-copy bound independently testable?

**Understanding target.** Interpret a constructive positive solution as feasibility evidence and a separating dual inequality as a certificate of impossibility. Sandwich the mean between square roots of a diagonal product state and obtain the weighted trace-norm test. Derive the geometric level weights from the two populations.

**Dependencies.** [M14](#m14-using-the-mixed-state-calibration-budget), [M15](#m15-a-random-walk-in-the-spectrum), [M18](#m18-completing-the-three-outcome-measurement), [M25](#m25-exact-finite-copy-feasibility).

**Conceptual connection.** Relate the finite principal matrices to the tridiagonal limit. Explain why a fixed-size numerical check alone cannot evaluate the coefficient.

**Sources.** [Spin-block program](../science/spin_program.md) · [Copy converse](../science/converse.md) · [Weighted diagonal tests](../science/common_limit.md#necessity-for-a-work-value).

### M27 Resolving the separate energy records

**Central question.** What changes when the data include both labeled energy marginals?

**Understanding target.** Track the two zero-work histories as distinct outcomes and identify the additional consistency constraints beyond the work mean and diagonal calibration.

**Dependencies.** [M01](#m01-energy-and-work-labels), [M06](#m06-the-two-nonzero-effects), [M12](#m12-the-full-operational-task), [M25](#m25-exact-finite-copy-feasibility).

**Conceptual connection.** Explain why the negative minor for the alternating receiver blocks a direct split of its zero effect. Relate both extra matrix inequalities to the two unchanged outcomes.

**Sources.** [Work model](../science/model.md) · [Spin-block program](../science/spin_program.md#separately-calibrated-energy-marginals).

### M28 Getting both marginals right

**Central question.** How can a receiver supply exact energy marginals without using too much probability for changes?

**Understanding target.** Explain why the positive and negative spectral parts fit at low spin. At high spin, use symmetry to compress two half-sample energy readings and a shared random threshold to couple them. Recover the one-bit probabilities in each sector. For the sharp copy limit, explain why undoing the diagonal weights after taking positive parts attains the weighted trace-norm bound on the interior levels.

**Dependencies.** [M10](#m10-spin-sectors-and-magnetic-levels), [M16](#m16-finite-copy-feasibility-at-half-mixing), [M22](#m22-central-and-outer-energy-layers), [M27](#m27-resolving-the-separate-energy-records).

**Conceptual connection.** Relate a low probability of disagreement to the ability to match the correlations required by the full two-point table. Explain why measuring on two independent copies alone misses those correlations away from half mixing.

**Sources.** [Joint construction](../science/joint_receiver.md#marginals-within-each-spin) · [Energy pair example](WATROUS_BRIDGE.md#keeping-both-energies) · [Interior levels](../science/common_limit.md#interior-construction).

### M29 Completing the four effects

**Central question.** How can a correction change the correlation without changing either marginal?

**Understanding target.** Bound the less frequent change by tracing the ladder operator in each layer. Explain why the two changes have equal shortfalls, how to distribute them across spins, and why the two unchanged effects remain positive on superpositions. Treat the two extreme layers separately.

**Dependencies.** [M11](#m11-calibration-across-one-energy-layer), [M21](#m21-filling-the-diagonal-calibration-budget), [M26](#m26-feasibility-evidence-and-converse-certificates), [M28](#m28-getting-both-marginals-right).

**Conceptual connection.** Compare the two one-excitation examples. Derive the shared subtraction used near a pole and explain why it fits below both change effects before the final addition. Use the geometric tail to control the minority probability.

**Sources.** [Layer bound](../science/joint_receiver.md#the-budget-in-an-energy-layer) · [Correction](../science/joint_receiver.md#completing-the-joint-measurement) · [Worked layer](WATROUS_BRIDGE.md#a-layer-with-one-excitation) · [Polar rule](../science/polar_receiver.md) · [Checks](../verification/README.md).

### M30 The complete measurement result

**Central question.** What becomes possible when the number of preparations can depend on the drive?

**Understanding target.** Recover the lower bound for a pair by subtracting the aligned bits. State both copy laws, explain the commuting endpoints and identify the rare event near a swap. Use the three spin ranges and the exact layer correction to recover both limits with the same coefficient. Explain what remains open about its closed form and the cost under uniformly rare changes.

**Dependencies.** [M12](#m12-the-full-operational-task), [M15](#m15-a-random-walk-in-the-spectrum), [M18](#m18-completing-the-three-outcome-measurement), [M23](#m23-normalization-and-the-optimal-reporting-exponent), [M24](#m24-a-streaming-measurement-route), [M29](#m29-completing-the-four-effects).

**Conceptual connection.** Reconcile the fixed-budget obstruction with the existence of a finite state-independent receiver for every known qubit drive. Explain why preserving both marginals has no leading copy penalty and why the two designs give different frequencies of change on coherent states.

**Sources.** [Work model](../science/model.md) · [Copy converse](../science/converse.md) · [Joint receiver](../science/joint_receiver.md) · [Common coefficient](../science/common_limit.md) · [Two zero histories](WATROUS_BRIDGE.md#the-price-of-keeping-the-two-zero-histories) · [Attribution and scope](../references/RELATED_WORK.md).
