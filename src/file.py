#!/usr/bin python3

## function to print the current operating system CPU Type x86_64 or x86_32 ##
###### ****************************************************************#######

def print_os_arch():
    import platform
    return (f"Current Machine OS Architecture: {platform.machine()}")

print(print_os_arch())
