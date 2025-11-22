#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import sys
import os

# 添加src目录到Python路径，以便可以直接运行
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from osgb23dtiles import osgb_to_b3dm_3dtiles, osgb_to_glb


def main():
    parser = argparse.ArgumentParser(description='Convert OSGB data to 3D Tiles or GLB format')
    parser.add_argument('-i', '--input', required=True, help='Input file or directory path')
    parser.add_argument('-o', '--output', required=True, help='Output file or directory path')
    parser.add_argument('--input_format', required=True, choices=['osgb', 'osgb_dir'],
                        help='Input format: osgb (single file) or osgb_dir (directory)')
    parser.add_argument('--output_format', required=True, choices=['glb', '3dtiles'],
                        help='Output format: glb (single file) or 3dtiles (directory)')

    args = parser.parse_args()

    # 根据输入和输出格式调用相应的函数
    if args.input_format == 'osgb' and args.output_format == 'glb':
        # 单个OSGB文件转GLB
        try:
            osgb_to_glb(args.input, args.output)
            print(f"Successfully converted {args.input} to {args.output}")
        except Exception as e:
            print(f"Error converting {args.input} to {args.output}: {e}", file=sys.stderr)
            return 1
    elif args.input_format == 'osgb_dir' and args.output_format == '3dtiles':
        # OSGB目录转3D Tiles
        try:
            osgb_to_b3dm_3dtiles(args.input, args.output)
            print(f"Successfully converted {args.input} to 3D Tiles in {args.output}")
        except Exception as e:
            print(f"Error converting {args.input} to 3D Tiles: {e}", file=sys.stderr)
            return 1
    else:
        print(f"Unsupported conversion: {args.input_format} to {args.output_format}", file=sys.stderr)
        return 1

    return 0


if __name__ == '__main__':
    sys.exit(main())
