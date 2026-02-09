import matplotlib.pyplot as plt
from decimal import Decimal, getcontext, ROUND_HALF_UP, ROUND_FLOOR

# 1. SETUP HIGH PRECISION
# We need more than 100 digits to have a "True" reference to compare against.
getcontext().prec = 150 

# A string of Pi to 110 decimal places (for reference)
# We use a string because standard math.pi is not precise enough.
PI_STRING = "3.141592653589793238462643383279502884197169399375105820974944592307816406286208998628034825342117067982148086513282306647"

def get_pi_truncated(n_decimals):
    """Cut off Pi after n decimals without rounding."""
    # Find the dot and slice the string
    dot_index = PI_STRING.find('.')
    # slice up to dot + 1 + n_decimals
    truncated_str = PI_STRING[:dot_index + 1 + n_decimals]
    return Decimal(truncated_str)

def get_pi_rounded(n_decimals):
    """Round Pi to n decimals."""
    # Create a full precision Decimal first
    full_pi = Decimal(PI_STRING)
    # Quantize acts as the rounding function in the Decimal module
    return full_pi.quantize(Decimal(f"1e-{n_decimals}"), rounding=ROUND_HALF_UP)

def calculate_sphere_volume(radius, pi_val):
    return (Decimal(4)/Decimal(3)) * pi_val * (Decimal(radius) ** 3)

# --- MAIN EXPERIMENT ---

# Let's use a large radius. If radius is small (like 1), the difference is tiny.
# If radius is huge (like 10,000), the error grows!
radius = 5000 
decimals_to_test = [20, 40, 60, 100]

# Calculate "True" Volume (using all available digits) for comparison
true_pi = Decimal(PI_STRING)
true_volume = calculate_sphere_volume(radius, true_pi)

errors_truncated = []
errors_rounded = []

print(f"{'Decimals':<10} | {'Type':<10} | {'Difference from True Volume':<30}")
print("-" * 60)

for d in decimals_to_test:
    # 1. Truncated Test
    pi_t = get_pi_truncated(d)
    vol_t = calculate_sphere_volume(radius, pi_t)
    diff_t = abs(true_volume - vol_t)
    errors_truncated.append(diff_t)
    
    # 2. Rounded Test
    pi_r = get_pi_rounded(d)
    vol_r = calculate_sphere_volume(radius, pi_r)
    diff_r = abs(true_volume - vol_r)
    errors_rounded.append(diff_r)

    print(f"{d:<10} | {'Trunc':<10} | {diff_t:.101f}...")
    print(f"{d:<10} | {'Round':<10} | {diff_r:.101f}...")

# --- PLOTTING RESULTS ---
# We use a Log Scale because the error drops MASSIVELY between 20 and 40.
# Without log scale, the 100th decimal error would be invisible.

plt.figure(figsize=(10, 6))
plt.plot(decimals_to_test, errors_truncated, marker='o', label='Truncation Error', linestyle='--')
plt.plot(decimals_to_test, errors_rounded, marker='s', label='Rounding Error', linestyle='-')

plt.title(f'Error in Sphere Volume (Radius={radius}) by Pi Precision')
plt.xlabel('Decimal Places of Pi')
plt.ylabel('Absolute Error (Difference from True Volume)')
plt.yscale('log') # Logarithmic scale is crucial here!
plt.grid(True, which="both", ls="-", alpha=0.5)
plt.legend()
plt.show()