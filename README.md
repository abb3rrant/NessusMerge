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

