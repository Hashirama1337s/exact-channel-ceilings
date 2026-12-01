/-
Teeth for PrintedDecimals.lean: every statement below is FALSE, so every proof must fail (the file must report one
error per theorem). They check that the `interval` tactic refuses a decimal that the bracket does not support.
-/
import QL.Num.Interval.Tactic

open Real

namespace ECCDecimalsTeeth

/-- False: the repository's older 10-digit bracket (lean/IcfA2.lean) cannot give the 12th digit: -log2 at its lower
end is 0.57770052146..., above the would-be upper end 0.5777005213. -/
theorem teeth_old_bracket_ising_k2 : -logb 2 (0.6700308736 : ℝ) < 0.5777005213 := by interval

/-- False: the 12-digit decimal rounded DOWN instead of up (log2(7)/4 = 0.7018387305144...). -/
theorem teeth_dicode_rounded_down : logb 2 7 / 4 < 0.701838730514 := by interval

/-- False by 2e-13: log2(3/2) = 0.584962500721156... -/
theorem teeth_ising_k1_13th_digit : -logb 2 (2 / 3 : ℝ) < 0.5849625007211 := by interval

/-- False: U(ising_k1) is above 0.584962500721 even at the upper end of its bracket. -/
theorem teeth_ising_k1 : -logb 2 (0.66666666666666667 : ℝ) < 0.584962500721 := by interval

/-- False: U(ising_k2) is above 0.577700521285 even at the upper end of its bracket. -/
theorem teeth_ising_k2 : -logb 2 (0.67003087368138721 : ℝ) < 0.577700521285 := by interval

/-- False: U(ising_k3) is above 0.547993471940 even at the upper end of its bracket. -/
theorem teeth_ising_k3 : -logb 2 (0.68397074684775840 : ℝ) < 0.547993471940 := by interval

/-- False: U(ising_k4) is above 0.547993471940 even at the upper end of its bracket. -/
theorem teeth_ising_k4 : -logb 2 (0.68397074684775840 : ℝ) < 0.547993471940 := by interval

/-- False: U(trapdoor_k1) is above 0.584962500721 even at the upper end of its bracket. -/
theorem teeth_trapdoor_k1 : -logb 2 (0.66666666666666667 : ℝ) < 0.584962500721 := by interval

/-- False: U(trapdoor_k2) is above 0.583041217353 even at the upper end of its bracket. -/
theorem teeth_trapdoor_k2 : -logb 2 (0.66755507953215489 : ℝ) < 0.583041217353 := by interval

/-- False: U(trapdoor_k3) is above 0.578638550259 even at the upper end of its bracket. -/
theorem teeth_trapdoor_k3 : -logb 2 (0.66959536647179902 : ℝ) < 0.578638550259 := by interval

/-- False: U(dec_1-2_k1) is above 0.701838730514 even at the upper end of its bracket. -/
theorem teeth_dec_1_2_k1 : -logb 2 (0.61478815295126437 : ℝ) < 0.701838730514 := by interval

/-- False: U(dec_1-2_k2) is above 0.680922005406 even at the upper end of its bracket. -/
theorem teeth_dec_1_2_k2 : -logb 2 (0.62376650694379374 : ℝ) < 0.680922005406 := by interval

/-- False: U(dec_3-7_k1) is above 0.789889390451 even at the upper end of its bracket. -/
theorem teeth_dec_3_7_k1 : -logb 2 (0.57838843454026604 : ℝ) < 0.789889390451 := by interval

/-- False: U(dec_1-10_k1) is above 1.165526175680 even at the upper end of its bracket. -/
theorem teeth_dec_1_10_k1 : -logb 2 (0.44580163853569544 : ℝ) < 1.165526175680 := by interval

/-- False: U(dec_5-8_k1) is above 0.541310668014 even at the upper end of its bracket. -/
theorem teeth_dec_5_8_k1 : -logb 2 (0.68714636267745278 : ℝ) < 0.541310668014 := by interval

/-- False: U(dec_2-9_k1) is above 1.030986665908 even at the upper end of its bracket. -/
theorem teeth_dec_2_9_k1 : -logb 2 (0.48937534822350688 : ℝ) < 1.030986665908 := by interval

/-- False: U(rllbec_1-2_k1) is above 0.396240625180 even at the upper end of its bracket. -/
theorem teeth_rllbec_1_2_k1 : -logb 2 (0.75983568565159255 : ℝ) < 0.396240625180 := by interval

/-- False: U(rllbec_1-2_k2) is above 0.393451906399 even at the upper end of its bracket. -/
theorem teeth_rllbec_1_2_k2 : -logb 2 (0.76130586284190368 : ℝ) < 0.393451906399 := by interval

/-- False: U(rllbec_1-2_k3) is above 0.393221956278 even at the upper end of its bracket. -/
theorem teeth_rllbec_1_2_k3 : -logb 2 (0.76142721650468498 : ℝ) < 0.393221956278 := by interval

/-- False: U(rllbec_1-4_k1) is above 0.553178934957 even at the upper end of its bracket. -/
theorem teeth_rllbec_1_4_k1 : -logb 2 (0.68151677105919864 : ℝ) < 0.553178934957 := by interval

/-- False: U(rllbsc_1-4_k1) is above 0.162774056820 even at the upper end of its bracket. -/
theorem teeth_rllbsc_1_4_k1 : -logb 2 (0.89330574368817044 : ℝ) < 0.162774056820 := by interval

/-- False: U(rllbsc_1-4_k2) is above 0.161436219986 even at the upper end of its bracket. -/
theorem teeth_rllbsc_1_4_k2 : -logb 2 (0.89413450623504396 : ℝ) < 0.161436219986 := by interval

/-- False: U(rllbsc_1-5_k1) is above 0.230625385199 even at the upper end of its bracket. -/
theorem teeth_rllbsc_1_5_k1 : -logb 2 (0.85226536829170224 : ℝ) < 0.230625385199 := by interval

/-- False: U(rllbsc_1-5_k2_a1) is above 0.228285681380 even at the upper end of its bracket. -/
theorem teeth_rllbsc_1_5_k2_a1 : -logb 2 (0.85364865879184352 : ℝ) < 0.228285681380 := by interval

/-- False: U(dec_3-11_k1) is above 0.973677752484 even at the upper end of its bracket. -/
theorem teeth_dec_3_11_k1 : -logb 2 (0.50920632602967342 : ℝ) < 0.973677752484 := by interval

/-- False: U(dec_4-9_k1) is above 0.770540818594 even at the upper end of its bracket. -/
theorem teeth_dec_4_9_k1 : -logb 2 (0.58619768732268164 : ℝ) < 0.770540818594 := by interval

/-- False: U(dec_7-12_k1) is above 0.595776655195 even at the upper end of its bracket. -/
theorem teeth_dec_7_12_k1 : -logb 2 (0.66168814851136534 : ℝ) < 0.595776655195 := by interval

/-- False: U(dec_2-5_k1) is above 0.824412196821 even at the upper end of its bracket. -/
theorem teeth_dec_2_5_k1 : -logb 2 (0.56471223856936712 : ℝ) < 0.824412196821 := by interval

/-- False: U(dec_2-7_k1) is above 0.958770437179 even at the upper end of its bracket. -/
theorem teeth_dec_2_7_k1 : -logb 2 (0.51449521433494461 : ℝ) < 0.958770437179 := by interval

/-- False: U(dec_5-6_k1) is above 0.252934476712 even at the upper end of its bracket. -/
theorem teeth_dec_5_6_k1 : -logb 2 (0.83918774986744231 : ℝ) < 0.252934476712 := by interval

/-- False: U(dec_3-13_k1) is above 1.021361321343 even at the upper end of its bracket. -/
theorem teeth_dec_3_13_k1 : -logb 2 (0.49265126906389255 : ℝ) < 1.021361321343 := by interval

/-- False: U(dec_5-9_k1) is above 0.631546292475 even at the upper end of its bracket. -/
theorem teeth_dec_5_9_k1 : -logb 2 (0.64548420911546029 : ℝ) < 0.631546292475 := by interval

end ECCDecimalsTeeth
