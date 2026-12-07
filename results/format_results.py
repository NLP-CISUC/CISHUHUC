import pandas as pd
from argparse import ArgumentParser

parser = ArgumentParser()
parser.add_argument('csv', type=str)
parser.add_argument('id', type=int)
args = parser.parse_args()

df = pd.read_csv(args.csv)
new_df = df.drop(columns='text')
new_df.columns = ['tweet_id', 'humour']
new_df.to_csv(f'results/CISHUHUC_{args.id}.csv', index=False)