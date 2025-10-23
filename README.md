# Nessus File Merger

A quick Python script to merge multiple .nessus files into a single file.

## Features

- Merges multiple .nessus scan files into one
- Preserves all scan data and host information
- Handles XML parsing errors gracefully
- Supports wildcard file patterns
- Creates output directories automatically
- Shows progress and statistics

## Usage

### Basic Usage
```bash
python nessus_merge.py file1.nessus file2.nessus -o merged.nessus
```

### Merge All .nessus Files in Directory
```bash
python nessus_merge.py *.nessus -o merged_all_scans.nessus
```

### Merge with Pattern Matching
```bash
python nessus_merge.py scan_*.nessus -o output/merged_scan.nessus
```

### Verbose Output
```bash
python nessus_merge.py *.nessus -o merged.nessus -v
```

## Requirements

- Python 3.x
- No additional dependencies (uses built-in libraries)

## How It Works

1. Takes the first .nessus file as the base
2. Extracts all `ReportHost` elements from subsequent files
3. Appends them to the base file's Report section
4. Updates the report name with timestamp
5. Saves the merged result

## Notes

- The script preserves the XML structure of the original Nessus files
- All host data from all scans will be included in the merged file
- The merged file will have a timestamp in the report name
- If files have overlapping hosts, they will appear multiple times in the merged file

## Example Output

```
Using scan1.nessus as base file
Merging scan2.nessus...
Added 15 hosts from scan2.nessus
Merging scan3.nessus...
Added 8 hosts from scan3.nessus
Successfully merged 3 files into merged.nessus
Total hosts in merged file: 35
Merge completed successfully!
```