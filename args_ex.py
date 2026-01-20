import argparse
import numpy as np
def main():

    inp = argparse.ArgumentParser()

    inp.add_argument("--int1", type=int,  nargs="+", default= [1,2,3])
    inp.add_argument("--int2", type=int, nargs="+", default=[3,4,5])

    args =inp.parse_args()
    
    print(np.array(args.int1) + np.array(args.int2))

if __name__ == "__main__":
    main()

