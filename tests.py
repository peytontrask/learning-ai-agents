from functions.get_files_info import get_files_info

print(f"Results for current directory:\n{get_files_info('calculator', '.')}\n")
print(f"Results for 'pkg' directory:\n{get_files_info('calculator', 'pkg')}\n")
print(f"Results for '/bin' directory:\n{get_files_info('calculator', '/bin')}\n")
print(f"Results for '../' directory:\n{get_files_info('calculator', '../')}\n")