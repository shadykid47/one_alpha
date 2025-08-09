import pandas as pd 
import numpy as np
import glob
import multiprocessing
from multiprocessing import Manager
import traceback

files = glob.glob('../../../../Volumes/Documents/Stock_data/NSE/1m/*')
print(f'LENGTH OF FILES: {len(files)}')

# Remove the global manager and log_returns - these will be created in main
# manager = Manager()
# log_returns = manager.list()


def compute_log_returns(args):
    file, log_returns = args
    try:
        print(file)
        df = pd.read_csv(file)
        df['timestamp'] = pd.to_datetime(df['timestamp'], format='%Y-%m-%d %H:%M:%S')
        df['log_returns'] = np.log(df['close'] / df['close'].shift(1))
        df = df.drop_duplicates(subset=['timestamp'], keep='last')
        df = df.set_index('timestamp')
        ret = df['log_returns']
        ret.name = file.split('/')[-1][:-4]
        log_returns.append(ret)
    
    except Exception as e:
        print(e)
        traceback.print_exc()
    
    
if __name__ == '__main__':
    # Create manager and shared list inside main block
    manager = Manager()
    log_returns = manager.list()
    
    # Create arguments for each worker (file and shared list)
    args = [(file, log_returns) for file in files]

    with multiprocessing.Pool(processes=4) as pool:
        pool.map(compute_log_returns, args)

    # Convert to pandas DataFrame and save
    log_returns_df = pd.concat(list(log_returns), axis=1)
    log_returns_df.to_pickle('log_returns.pkl')
    print(f'Saved log returns for {len(log_returns_df.columns)} stocks')