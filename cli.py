"""Command-line runner for data-lineage-tracker."""
import argparse
from pathlib import Path
from pipeline import run

def main():
    parser=argparse.ArgumentParser(description='Builds a dataset dependency graph and lists downstream assets affected by a source change.')
    parser.add_argument('--input',default=str(Path(__file__).parent/'data'/'sample.csv'))
    parser.add_argument('--output',default='output.json')
    args=parser.parse_args()
    result=run(args.input,args.output)
    print(f"Wrote {args.output} with {len(result)} result sections")

if __name__=='__main__': main()
