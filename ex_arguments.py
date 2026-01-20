import argparse

def main():

    my_parser = argparse.ArgumentParser()

    my_parser.add_argument("--name", choices=["samar", "abdul"], default="sankar", help="ur name")
    my_parser.add_argument("--code",type=int)
    my_parser.add_argument("--marks", nargs="+", type=int)
    my_parser.add_argument("--verbose", action="store_true", default="True")

    args = my_parser.parse_args()

    def vprint(*vals, **kw):

        if args.verbose==1:
            print(*vals,**kw)


    vprint("Verbose on")   

    print(args.name,"is coded by",args.code, "and he scores", args.marks)



    

if __name__ == "__main__":
    main()