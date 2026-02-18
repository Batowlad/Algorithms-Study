from time import perf_counter
nemo = ["nemo"] * 1000000

def find_nemo(array):
    time_0 = perf_counter()
    for i in range(len(array)):
        if array[i] == "nemo":
            print("Found Nemo!")
    
    time_1 = perf_counter()
    print(f"{time_1 - time_0} miliseconds")

find_nemo(nemo)
