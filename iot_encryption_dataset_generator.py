"""
iot_encryption_dataset_generator.py
Generates realistic and comprehensive CSV datasets for IoT encryption research
with multiple test scenarios, payload sizes, and environmental conditions.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

np.random.seed(42)
random.seed(42)

# =============================================================================
# CONFIGURATION
# =============================================================================

# IoT Platforms with test specifications
PLATFORMS = {
    'Arduino Nano': {
        'cpu_mhz': 16,
        'ram_kb': 2,
        'flash_kb': 32,
        'voltage': 5.0,
        'base_current_ma': 19
    },
    'Arduino Micro': {
        'cpu_mhz': 16,
        'ram_kb': 2.5,
        'flash_kb': 32,
        'voltage': 5.0,
        'base_current_ma': 20
    },
    'ESP8266': {
        'cpu_mhz': 80,
        'ram_kb': 80,
        'flash_kb': 4096,
        'voltage': 3.3,
        'base_current_ma': 80
    },
    'ESP32': {
        'cpu_mhz': 240,
        'ram_kb': 520,
        'flash_kb': 4096,
        'voltage': 3.3,
        'base_current_ma': 160
    },
    'STM32F103': {
        'cpu_mhz': 72,
        'ram_kb': 20,
        'flash_kb': 128,
        'voltage': 3.3,
        'base_current_ma': 36
    },
    'Raspberry Pi Pico': {
        'cpu_mhz': 133,
        'ram_kb': 264,
        'flash_kb': 2048,
        'voltage': 3.3,
        'base_current_ma': 100
    },
    'nRF52840': {
        'cpu_mhz': 64,
        'ram_kb': 256,
        'flash_kb': 1024,
        'voltage': 3.3,
        'base_current_ma': 15
    },
    'MSP430': {
        'cpu_mhz': 16,
        'ram_kb': 16,
        'flash_kb': 256,
        'voltage': 3.0,
        'base_current_ma': 8
    }
}

# Encryption Algorithms with realistic characteristics
ALGORITHMS = {
    'AES-128-ECB': {
        'key_bits': 128,
        'block_bits': 128,
        'rounds': 10,
        'security_level': 9.2,
        'base_cycles': 1200,
        'ram_overhead': 176,
        'flash_size': 13000
    },
    'AES-128-CBC': {
        'key_bits': 128,
        'block_bits': 128,
        'rounds': 10,
        'security_level': 9.5,
        'base_cycles': 1300,
        'ram_overhead': 192,
        'flash_size': 13500
    },
    'AES-256-ECB': {
        'key_bits': 256,
        'block_bits': 128,
        'rounds': 14,
        'security_level': 9.8,
        'base_cycles': 1680,
        'ram_overhead': 240,
        'flash_size': 14200
    },
    'AES-256-CBC': {
        'key_bits': 256,
        'block_bits': 128,
        'rounds': 14,
        'security_level': 9.9,
        'base_cycles': 1780,
        'ram_overhead': 256,
        'flash_size': 14800
    },
    'SPECK-128/128': {
        'key_bits': 128,
        'block_bits': 128,
        'rounds': 32,
        'security_level': 6.8,
        'base_cycles': 720,
        'ram_overhead': 96,
        'flash_size': 9500
    },
    'SPECK-128/192': {
        'key_bits': 192,
        'block_bits': 128,
        'rounds': 33,
        'security_level': 7.2,
        'base_cycles': 750,
        'ram_overhead': 112,
        'flash_size': 10200
    },
    'SPECK-128/256': {
        'key_bits': 256,
        'block_bits': 128,
        'rounds': 34,
        'security_level': 7.5,
        'base_cycles': 780,
        'ram_overhead': 128,
        'flash_size': 10800
    },
    'ASCON-128': {
        'key_bits': 128,
        'block_bits': 64,
        'rounds': 12,
        'security_level': 8.7,
        'base_cycles': 1680,
        'ram_overhead': 80,
        'flash_size': 15500
    },
    'ASCON-128a': {
        'key_bits': 128,
        'block_bits': 128,
        'rounds': 8,
        'security_level': 8.5,
        'base_cycles': 1120,
        'ram_overhead': 96,
        'flash_size': 16000
    },
    'ChaCha20': {
        'key_bits': 256,
        'block_bits': 512,
        'rounds': 20,
        'security_level': 9.3,
        'base_cycles': 840,
        'ram_overhead': 128,
        'flash_size': 12000
    },
    'PRESENT-80': {
        'key_bits': 80,
        'block_bits': 64,
        'rounds': 31,
        'security_level': 7.0,
        'base_cycles': 960,
        'ram_overhead': 72,
        'flash_size': 10500
    },
    'PRESENT-128': {
        'key_bits': 128,
        'block_bits': 64,
        'rounds': 31,
        'security_level': 7.8,
        'base_cycles': 1020,
        'ram_overhead': 88,
        'flash_size': 11200
    },
    'Grain-128': {
        'key_bits': 128,
        'block_bits': 1,
        'rounds': 256,
        'security_level': 7.5,
        'base_cycles': 780,
        'ram_overhead': 64,
        'flash_size': 8900
    },
    'Trivium': {
        'key_bits': 80,
        'block_bits': 1,
        'rounds': 1152,
        'security_level': 7.2,
        'base_cycles': 840,
        'ram_overhead': 68,
        'flash_size': 9200
    },
    'SIMON-128/128': {
        'key_bits': 128,
        'block_bits': 128,
        'rounds': 68,
        'security_level': 7.0,
        'base_cycles': 900,
        'ram_overhead': 88,
        'flash_size': 9800
    }
}

# Test scenarios
PAYLOAD_SIZES = [16, 32, 64, 128, 256, 512, 1024]  # bytes
TEMPERATURES = [0, 25, 50, 75]  # Celsius
TEST_ITERATIONS = [1, 5, 10]  # Number of test runs per configuration

# =============================================================================
# HELPER FUNCTIONS
# =============================================================================

def calculate_encryption_metrics(platform, algorithm, payload_size, temperature, iteration):
    """Calculate realistic encryption performance metrics"""
    
    p = PLATFORMS[platform]
    a = ALGORITHMS[algorithm]
    
    # Temperature impact (performance degrades at extremes)
    temp_factor = 1.0
    if temperature < 15:
        temp_factor = 1.05 + (15 - temperature) * 0.002
    elif temperature > 40:
        temp_factor = 1.0 + (temperature - 40) * 0.003
    
    # CPU frequency impact
    cpu_factor = p['cpu_mhz'] / 16  # Normalized to 16MHz
    
    # Calculate cycles needed
    blocks = np.ceil(payload_size / (a['block_bits'] / 8))
    total_cycles = a['base_cycles'] * blocks * temp_factor / cpu_factor
    
    # Add some realistic variance
    variance = np.random.normal(1.0, 0.05)
    total_cycles *= variance
    
    # Calculate time (microseconds)
    encryption_time_us = (total_cycles / p['cpu_mhz']) * variance
    decryption_time_us = encryption_time_us * np.random.uniform(0.95, 1.08)
    
    # Throughput (bytes per second)
    enc_throughput = (payload_size / encryption_time_us) * 1e6
    dec_throughput = (payload_size / decryption_time_us) * 1e6
    
    # Memory usage
    ram_usage = a['ram_overhead'] + (payload_size * 1.5) + np.random.randint(-20, 20)
    rom_usage = a['flash_size'] + np.random.randint(-500, 500)
    flash_usage = rom_usage * 1.1
    
    # Energy calculation (mJ)
    active_current = p['base_current_ma'] + (a['base_cycles'] / 1000)
    energy_mj = (p['voltage'] * active_current * encryption_time_us / 1000) * variance
    
    # Latency
    latency_us = encryption_time_us + np.random.uniform(5, 25)
    
    # Power consumption (mW)
    power_mw = (p['voltage'] * active_current)
    
    return {
        'Encryption_Time_us': round(encryption_time_us, 2),
        'Decryption_Time_us': round(decryption_time_us, 2),
        'Encryption_Throughput_Bps': round(enc_throughput, 2),
        'Decryption_Throughput_Bps': round(dec_throughput, 2),
        'RAM_Usage_Bytes': int(ram_usage),
        'ROM_Usage_Bytes': int(rom_usage),
        'Flash_Usage_Bytes': int(flash_usage),
        'Energy_Consumption_mJ': round(energy_mj, 3),
        'Power_Consumption_mW': round(power_mw, 2),
        'Latency_us': round(latency_us, 2),
        'CPU_Cycles': int(total_cycles),
        'Code_Size_Bytes': int(rom_usage)
    }

# =============================================================================
# GENERATE MAIN DATASET
# =============================================================================

print("="*80)
print("IoT ENCRYPTION DATASET GENERATOR")
print("="*80)
print("\nGenerating comprehensive dataset...")

main_data = []
test_id = 1

for platform_name, platform_specs in PLATFORMS.items():
    for algo_name, algo_specs in ALGORITHMS.items():
        for payload in PAYLOAD_SIZES:
            for temp in TEMPERATURES:
                for iteration in TEST_ITERATIONS:
                    
                    metrics = calculate_encryption_metrics(
                        platform_name, algo_name, payload, temp, iteration
                    )
                    
                    # Generate timestamp
                    timestamp = datetime.now() - timedelta(
                        days=random.randint(0, 180),
                        hours=random.randint(0, 23),
                        minutes=random.randint(0, 59)
                    )
                    
                    record = {
                        'Test_ID': test_id,
                        'Timestamp': timestamp.strftime('%Y-%m-%d %H:%M:%S'),
                        'Platform': platform_name,
                        'Algorithm': algo_name,
                        'Key_Size_Bits': algo_specs['key_bits'],
                        'Block_Size_Bits': algo_specs['block_bits'],
                        'Payload_Size_Bytes': payload,
                        'Temperature_C': temp,
                        'CPU_Frequency_MHz': platform_specs['cpu_mhz'],
                        'RAM_Available_KB': platform_specs['ram_kb'],
                        'Flash_Available_KB': platform_specs['flash_kb'],
                        'Operating_Voltage_V': platform_specs['voltage'],
                        'Test_Iteration': iteration,
                        'Security_Score': algo_specs['security_level'],
                        'Algorithm_Rounds': algo_specs['rounds'],
                        **metrics
                    }
                    
                    # Add derived metrics
                    record['Energy_Efficiency_Bps_per_mJ'] = round(
                        record['Encryption_Throughput_Bps'] / record['Energy_Consumption_mJ'], 2
                    )
                    record['Memory_Footprint_Bytes'] = (
                        record['RAM_Usage_Bytes'] + record['Flash_Usage_Bytes']
                    )
                    record['Performance_Score'] = round(
                        (record['Encryption_Throughput_Bps'] / 100000) * 
                        (record['Security_Score'] / 10) * 
                        (1 / (record['Energy_Consumption_mJ'] / 10)), 2
                    )
                    
                    # Success rate (realistic failure modeling)
                    success_prob = 0.98 if temp < 70 else 0.92
                    record['Test_Success'] = 'Pass' if np.random.random() < success_prob else 'Fail'
                    
                    main_data.append(record)
                    test_id += 1

df_main = pd.DataFrame(main_data)

# =============================================================================
# GENERATE SPECIALIZED DATASETS
# =============================================================================

# 1. Summary Statistics Dataset
print("\nGenerating summary statistics dataset...")
summary_data = df_main.groupby(['Platform', 'Algorithm']).agg({
    'Encryption_Throughput_Bps': ['mean', 'std', 'min', 'max'],
    'Energy_Consumption_mJ': ['mean', 'std', 'min', 'max'],
    'RAM_Usage_Bytes': ['mean', 'std'],
    'Flash_Usage_Bytes': ['mean', 'std'],
    'Security_Score': 'first',
    'Test_Success': lambda x: (x == 'Pass').sum() / len(x) * 100
}).round(2)

summary_data.columns = ['_'.join(col).strip() for col in summary_data.columns.values]
summary_data = summary_data.reset_index()

# 2. Best Performers Dataset
print("Generating best performers dataset...")
best_performers = []

categories = {
    'Highest_Throughput': ('Encryption_Throughput_Bps', False),
    'Lowest_Energy': ('Energy_Consumption_mJ', True),
    'Lowest_Memory': ('Memory_Footprint_Bytes', True),
    'Highest_Security': ('Security_Score', False),
    'Best_Efficiency': ('Energy_Efficiency_Bps_per_mJ', False)
}

for category, (metric, ascending) in categories.items():
    top_5 = df_main.nsmallest(5, metric) if ascending else df_main.nlargest(5, metric)
    for idx, row in top_5.iterrows():
        best_performers.append({
            'Category': category,
            'Rank': len([r for r in best_performers if r['Category'] == category]) + 1,
            'Platform': row['Platform'],
            'Algorithm': row['Algorithm'],
            'Metric_Value': row[metric],
            'Payload_Size_Bytes': row['Payload_Size_Bytes'],
            'Temperature_C': row['Temperature_C']
        })

df_best = pd.DataFrame(best_performers)

# 3. Platform Comparison Dataset
print("Generating platform comparison dataset...")
platform_comparison = df_main.groupby('Platform').agg({
    'Encryption_Throughput_Bps': 'mean',
    'Energy_Consumption_mJ': 'mean',
    'RAM_Usage_Bytes': 'mean',
    'Flash_Usage_Bytes': 'mean',
    'Performance_Score': 'mean',
    'Test_Success': lambda x: (x == 'Pass').sum() / len(x) * 100
}).round(2).reset_index()

# 4. Algorithm Comparison Dataset
print("Generating algorithm comparison dataset...")
algorithm_comparison = df_main.groupby('Algorithm').agg({
    'Encryption_Throughput_Bps': 'mean',
    'Energy_Consumption_mJ': 'mean',
    'RAM_Usage_Bytes': 'mean',
    'Flash_Usage_Bytes': 'mean',
    'Security_Score': 'first',
    'Performance_Score': 'mean'
}).round(2).reset_index()

# 5. Temperature Impact Dataset
print("Generating temperature impact dataset...")
temp_impact = df_main.groupby(['Algorithm', 'Temperature_C']).agg({
    'Encryption_Throughput_Bps': 'mean',
    'Energy_Consumption_mJ': 'mean',
    'Test_Success': lambda x: (x == 'Pass').sum() / len(x) * 100
}).round(2).reset_index()

# =============================================================================
# SAVE ALL DATASETS
# =============================================================================

print("\n" + "="*80)
print("SAVING CSV FILES")
print("="*80)

datasets = {
    'iot_encryption_full_dataset.csv': df_main,
    'iot_encryption_summary.csv': summary_data,
    'iot_encryption_best_performers.csv': df_best,
    'iot_encryption_platform_comparison.csv': platform_comparison,
    'iot_encryption_algorithm_comparison.csv': algorithm_comparison,
    'iot_encryption_temperature_impact.csv': temp_impact
}

for filename, dataframe in datasets.items():
    dataframe.to_csv(filename, index=False)
    print(f"✓ {filename:<45} {len(dataframe):>6} rows")

# =============================================================================
# PRINT STATISTICS
# =============================================================================

print("\n" + "="*80)
print("DATASET STATISTICS")
print("="*80)
print(f"\nTotal test records:      {len(df_main):,}")
print(f"Platforms tested:        {len(PLATFORMS)}")
print(f"Algorithms tested:       {len(ALGORITHMS)}")
print(f"Payload sizes:           {len(PAYLOAD_SIZES)}")
print(f"Temperature conditions:  {len(TEMPERATURES)}")
print(f"Test iterations:         {len(TEST_ITERATIONS)}")
print(f"\nSuccess rate:            {(df_main['Test_Success'] == 'Pass').sum() / len(df_main) * 100:.1f}%")

print("\n" + "="*80)
print("SAMPLE DATA PREVIEW")
print("="*80)
print(df_main.head(10).to_string(index=False))

print("\n" + "="*80)
print("TOP 5 BY THROUGHPUT")
print("="*80)
top_throughput = df_main.nlargest(5, 'Encryption_Throughput_Bps')[
    ['Platform', 'Algorithm', 'Payload_Size_Bytes', 'Encryption_Throughput_Bps', 'Temperature_C']
]
print(top_throughput.to_string(index=False))

print("\n" + "="*80)
print("DATASET GENERATION COMPLETE!")
print("="*80)
print("\nAll CSV files have been generated successfully!")
print("Use these files for comprehensive IoT encryption analysis.\n")