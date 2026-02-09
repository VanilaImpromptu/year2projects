### **Output:**

<img width="1244" height="820" alt="image" src="https://github.com/user-attachments/assets/5a9cb2d0-88d2-4b1d-8ff2-ff7a3a280aa2" />
<img width="1268" height="245" alt="image" src="https://github.com/user-attachments/assets/c6d65b63-bbe7-40fd-ba1a-2d2b9a244f8e" />


### **Summary of Findings**

**1. Precision vs. Error ( The "Big Picture" )**
The experiment confirmed that increasing the number of decimal places in Pi results in an **exponential decrease** in calculation error.

* **20 Decimals:** Produced an error magnitude of approximately  (visible but small).
* **100 Decimals:** Produced an error magnitude of approximately  (microscopic).
* **Conclusion:** The straight line on the logarithmic graph proves that error does not just "drop" linearly; it vanishes at an exponential rate as precision increases.

**2. Truncation vs. Rounding ( The Specific Comparison )**
While both methods followed the same general trend, **Rounding consistently produced slightly lower error than Truncation.**

* **Truncation:** Simply cuts off digits (e.g., ), which inherently "underestimates" the true value.
* **Rounding:** Adjusts the last digit to the nearest neighbor (e.g., ), effectively keeping the value closer to the "True Pi."
* **Observation:** Although the difference between the two methods is invisible on the logarithmic scale (because the error drop between 20 and 40 digits is so massive), the raw data tables confirm that rounding is mathematically superior for minimizing error.

**3. Error Propagation**
Unlike a simple digit-check, this experiment demonstrated **Error Propagation**.

* By using the formula for the Volume of a Sphere () with a large radius (), we successfully amplified tiny microscopic errors in Pi into measurable differences in the final result.
* This proves that in large-scale computing (like astronomy or physics simulations), even a small lack of precision in a constant like Pi can "snowball" into a significant error in the final calculation.


For high-precision computing, **Rounding is the preferred method** over Truncation, and using **at least 40-60 decimal places** is necessary to eliminate significant error propagation in large-scale calculations.
