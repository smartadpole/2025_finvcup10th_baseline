import argparse
import os
import os.path as osp

import pandas as pd


def parse_args():
    parser = argparse.ArgumentParser(description='prepare csv files')
    parser.add_argument('--dataset_root', type=str, default='', help='dataset root path')
    parser.add_argument('--output_path', type=str, default='', help='output csv path')
    args = parser.parse_args()
    return args



if __name__ == '__main__':
    args = parse_args()
    root = args.dataset_root
    files = os.listdir(root)
    files = [osp.join(root, f) for f in files]
    df = pd.DataFrame(files, columns=['image_name'])
    df.to_csv(args.output_path, index=False)
