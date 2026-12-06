total_seconds = 3725
hours = total_seconds // 3600
leftover_seconds = total_seconds % 3600
minutes = leftover_seconds // 60
seconds = leftover_seconds % 60
print(f"{hours} h {minutes} min {seconds} s")
