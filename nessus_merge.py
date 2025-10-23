#!/usr/bin/env python3
"""
Nessus File Merger
A quick script to merge multiple .nessus files into a single file.

Usage:
    python nessus_merge.py file1.nessus file2.nessus file3.nessus -o merged.nessus
    python nessus_merge.py *.nessus -o merged_scan.nessus
"""

import argparse
import xml.etree.ElementTree as ET
import os
import sys
from datetime import datetime


def merge_nessus_files(input_files, output_file):
    """
    Merge multiple .nessus files into a single file.
    
    Args:
        input_files (list): List of input .nessus file paths
        output_file (str): Output file path for merged .nessus file
    """
    if not input_files:
        print("Error: No input files provided")
        return False
    
    # Parse the first file as the base
    try:
        base_tree = ET.parse(input_files[0])
        base_root = base_tree.getroot()
        print(f"Using {input_files[0]} as base file")
    except ET.ParseError as e:
        print(f"Error parsing {input_files[0]}: {e}")
        return False
    except FileNotFoundError:
        print(f"Error: File {input_files[0]} not found")
        return False
    
    # Find the Report element in the base file
    base_report = base_root.find('.//Report')
    if base_report is None:
        print("Error: No Report element found in base file")
        return False
    
    # Merge additional files
    for file_path in input_files[1:]:
        try:
            print(f"Merging {file_path}...")
            tree = ET.parse(file_path)
            root = tree.getroot()
            
            # Find ReportHost elements in the current file
            report = root.find('.//Report')
            if report is None:
                print(f"Warning: No Report element found in {file_path}, skipping...")
                continue
            
            report_hosts = report.findall('ReportHost')
            
            # Add all ReportHost elements to the base report
            for host in report_hosts:
                base_report.append(host)
            
            print(f"Added {len(report_hosts)} hosts from {file_path}")
            
        except ET.ParseError as e:
            print(f"Error parsing {file_path}: {e}")
            continue
        except FileNotFoundError:
            print(f"Warning: File {file_path} not found, skipping...")
            continue
    
    # Update the report name to indicate it's merged
    report_name = base_report.get('name', 'Merged Report')
    base_report.set('name', f"Merged Report - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Write the merged file
    try:
        # Create output directory if it doesn't exist
        output_dir = os.path.dirname(output_file)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        base_tree.write(output_file, encoding='utf-8', xml_declaration=True)
        print(f"Successfully merged {len(input_files)} files into {output_file}")
        
        # Count total hosts in merged file
        total_hosts = len(base_report.findall('ReportHost'))
        print(f"Total hosts in merged file: {total_hosts}")
        
        return True
        
    except Exception as e:
        print(f"Error writing output file: {e}")
        return False


def main():
    parser = argparse.ArgumentParser(
        description='Merge multiple .nessus files into a single file',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python nessus_merge.py scan1.nessus scan2.nessus -o merged.nessus
  python nessus_merge.py *.nessus -o all_scans.nessus
  python nessus_merge.py scan*.nessus -o output/merged_scan.nessus
        """
    )
    
    parser.add_argument('input_files', nargs='+', 
                       help='Input .nessus files to merge')
    parser.add_argument('-o', '--output', required=True,
                       help='Output file path for merged .nessus file')
    parser.add_argument('-v', '--verbose', action='store_true',
                       help='Enable verbose output')
    
    args = parser.parse_args()
    
    # Validate input files
    valid_files = []
    for file_path in args.input_files:
        if os.path.exists(file_path):
            if file_path.lower().endswith('.nessus'):
                valid_files.append(file_path)
            else:
                print(f"Warning: {file_path} doesn't have .nessus extension")
                valid_files.append(file_path)  # Still include it
        else:
            print(f"Warning: {file_path} does not exist")
    
    if not valid_files:
        print("Error: No valid input files found")
        sys.exit(1)
    
    if len(valid_files) == 1:
        print("Warning: Only one input file provided. Consider copying instead of merging.")
    
    print(f"Merging {len(valid_files)} files...")
    if args.verbose:
        for f in valid_files:
            print(f"  - {f}")
    
    success = merge_nessus_files(valid_files, args.output)
    
    if success:
        print("Merge completed successfully!")
        sys.exit(0)
    else:
        print("Merge failed!")
        sys.exit(1)


if __name__ == '__main__':
    main()