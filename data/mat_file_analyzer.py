#!/usr/bin/env python3
"""
MAT File Analyzer and Visualizer
This script loads .mat files from the s1 directory and provides visualization capabilities.
"""

import os
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from scipy.io import loadmat
import glob

class MatFileAnalyzer:
    def __init__(self, data_dir="data/s1"):
        self.data_dir = data_dir
        self.mat_files = []
        self.loaded_data = {}
        
    def discover_mat_files(self):
        """Find all .mat files in the specified directory"""
        pattern = os.path.join(self.data_dir, "*.mat")
        self.mat_files = glob.glob(pattern)
        print(f"Found {len(self.mat_files)} .mat files:")
        for file in self.mat_files:
            print(f"  - {os.path.basename(file)}")
        return self.mat_files
    
    def load_mat_file(self, file_path):
        """Load a single .mat file and return its contents"""
        try:
            mat_data = loadmat(file_path)
            print(f"\nLoading: {os.path.basename(file_path)}")
            print("Keys in .mat file:")
            for key in mat_data.keys():
                if not key.startswith('__'):  # Skip metadata keys
                    data = mat_data[key]
                    print(f"  - {key}: shape={data.shape}, dtype={data.dtype}")
            return mat_data
        except Exception as e:
            print(f"Error loading {file_path}: {e}")
            return None
    
    def load_all_files(self):
        """Load all .mat files and store them"""
        if not self.mat_files:
            self.discover_mat_files()
        
        for file_path in self.mat_files:
            filename = os.path.basename(file_path)
            self.loaded_data[filename] = self.load_mat_file(file_path)
    
    def explore_data_structure(self, file_key=None):
        """Explore the structure of loaded data"""
        if file_key is None:
            file_key = list(self.loaded_data.keys())[0]
        
        if file_key not in self.loaded_data:
            print(f"File {file_key} not found in loaded data")
            return
        
        mat_data = self.loaded_data[file_key]
        print(f"\nDetailed structure of {file_key}:")
        
        for key, data in mat_data.items():
            if not key.startswith('__'):
                print(f"\nKey: {key}")
                print(f"  Type: {type(data)}")
                print(f"  Shape: {data.shape}")
                print(f"  Data type: {data.dtype}")
                
                if data.size < 20:  # Show small arrays
                    print(f"  Data: {data}")
                else:
                    print(f"  Min: {np.min(data):.4f}, Max: {np.max(data):.4f}")
                    print(f"  Mean: {np.mean(data):.4f}, Std: {np.std(data):.4f}")
    
    def visualize_signal(self, file_key, signal_key=None, channel=0, start_sample=0, num_samples=1000):
        """Visualize a signal from the loaded data"""
        if file_key not in self.loaded_data:
            print(f"File {file_key} not found")
            return
        
        mat_data = self.loaded_data[file_key]
        
        # If no signal key specified, find the first non-metadata key
        if signal_key is None:
            signal_keys = [k for k in mat_data.keys() if not k.startswith('__')]
            if not signal_keys:
                print("No signal data found")
                return
            signal_key = signal_keys[0]
        
        if signal_key not in mat_data:
            print(f"Signal key {signal_key} not found in {file_key}")
            return
        
        signal_data = mat_data[signal_key]
        
        # Handle different data shapes
        if len(signal_data.shape) == 1:
            # 1D signal
            data_to_plot = signal_data[start_sample:start_sample+num_samples]
            x_axis = np.arange(len(data_to_plot))
        elif len(signal_data.shape) == 2:
            # 2D signal - select channel
            if channel >= signal_data.shape[0]:
                channel = 0
            data_to_plot = signal_data[channel, start_sample:start_sample+num_samples]
            x_axis = np.arange(len(data_to_plot))
        else:
            print(f"Unsupported data shape: {signal_data.shape}")
            return
        
        # Create visualization
        plt.figure(figsize=(12, 6))
        plt.plot(x_axis, data_to_plot)
        plt.title(f'Signal from {file_key} - {signal_key} (Channel {channel})')
        plt.xlabel('Sample')
        plt.ylabel('Amplitude')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.show()
        
        return data_to_plot
    
    def compare_signals(self, signal_key=None, channel=0, start_sample=0, num_samples=1000):
        """Compare the same signal across all loaded files"""
        if not self.loaded_data:
            print("No data loaded")
            return
        
        plt.figure(figsize=(15, 10))
        
        for i, (file_key, mat_data) in enumerate(self.loaded_data.items()):
            if signal_key is None:
                signal_keys = [k for k in mat_data.keys() if not k.startswith('__')]
                if not signal_keys:
                    continue
                current_signal_key = signal_keys[0]
            else:
                current_signal_key = signal_key
            
            if current_signal_key not in mat_data:
                continue
            
            signal_data = mat_data[current_signal_key]
            
            # Handle different data shapes
            if len(signal_data.shape) == 1:
                data_to_plot = signal_data[start_sample:start_sample+num_samples]
            elif len(signal_data.shape) == 2:
                if channel >= signal_data.shape[0]:
                    channel = 0
                data_to_plot = signal_data[channel, start_sample:start_sample+num_samples]
            else:
                continue
            
            plt.subplot(len(self.loaded_data), 1, i+1)
            plt.plot(data_to_plot)
            plt.title(f'{file_key} - {current_signal_key}')
            plt.ylabel('Amplitude')
            plt.grid(True, alpha=0.3)
        
        plt.xlabel('Sample')
        plt.tight_layout()
        plt.show()
    
    def save_to_csv(self, file_key, signal_key=None, output_dir="data/converted"):
        """Save .mat data to CSV format"""
        if file_key not in self.loaded_data:
            print(f"File {file_key} not found")
            return
        
        mat_data = self.loaded_data[file_key]
        
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
        
        if signal_key is None:
            # Save all non-metadata keys
            for key, data in mat_data.items():
                if not key.startswith('__'):
                    df = pd.DataFrame(data)
                    output_file = os.path.join(output_dir, f"{file_key}_{key}.csv")
                    df.to_csv(output_file, index=False)
                    print(f"Saved {key} to {output_file}")
        else:
            if signal_key in mat_data:
                df = pd.DataFrame(mat_data[signal_key])
                output_file = os.path.join(output_dir, f"{file_key}_{signal_key}.csv")
                df.to_csv(output_file, index=False)
                print(f"Saved {signal_key} to {output_file}")
            else:
                print(f"Signal key {signal_key} not found")

def main():
    """Main function to demonstrate the analyzer"""
    print("MAT File Analyzer and Visualizer")
    print("=" * 40)
    
    # Initialize analyzer
    analyzer = MatFileAnalyzer()
    
    # Discover and load files
    analyzer.discover_mat_files()
    analyzer.load_all_files()
    
    if not analyzer.loaded_data:
        print("No .mat files found or loaded successfully")
        return
    
    # Explore data structure
    print("\n" + "=" * 40)
    print("DATA STRUCTURE EXPLORATION")
    print("=" * 40)
    analyzer.explore_data_structure()
    
    # Interactive menu
    while True:
        print("\n" + "=" * 40)
        print("OPTIONS:")
        print("1. Explore data structure")
        print("2. Visualize signal")
        print("3. Compare signals across files")
        print("4. Save to CSV")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == '1':
            file_key = input("Enter file key (or press Enter for first file): ").strip()
            if not file_key:
                file_key = list(analyzer.loaded_data.keys())[0]
            analyzer.explore_data_structure(file_key)
        
        elif choice == '2':
            file_key = input("Enter file key (or press Enter for first file): ").strip()
            if not file_key:
                file_key = list(analyzer.loaded_data.keys())[0]
            
            signal_key = input("Enter signal key (or press Enter for first signal): ").strip()
            if not signal_key:
                signal_key = None
            
            try:
                channel = int(input("Enter channel (default 0): ").strip() or "0")
                start_sample = int(input("Enter start sample (default 0): ").strip() or "0")
                num_samples = int(input("Enter number of samples (default 1000): ").strip() or "1000")
            except ValueError:
                channel, start_sample, num_samples = 0, 0, 1000
            
            analyzer.visualize_signal(file_key, signal_key, channel, start_sample, num_samples)
        
        elif choice == '3':
            signal_key = input("Enter signal key (or press Enter for first signal): ").strip()
            if not signal_key:
                signal_key = None
            
            try:
                channel = int(input("Enter channel (default 0): ").strip() or "0")
                start_sample = int(input("Enter start sample (default 0): ").strip() or "0")
                num_samples = int(input("Enter number of samples (default 1000): ").strip() or "1000")
            except ValueError:
                channel, start_sample, num_samples = 0, 0, 1000
            
            analyzer.compare_signals(signal_key, channel, start_sample, num_samples)
        
        elif choice == '4':
            file_key = input("Enter file key (or press Enter for first file): ").strip()
            if not file_key:
                file_key = list(analyzer.loaded_data.keys())[0]
            
            signal_key = input("Enter signal key (or press Enter for all signals): ").strip()
            if not signal_key:
                signal_key = None
            
            analyzer.save_to_csv(file_key, signal_key)
        
        elif choice == '5':
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
