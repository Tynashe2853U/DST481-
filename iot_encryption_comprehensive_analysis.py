"""
iot_encryption_comprehensive_analysis.py
Author: Tinashe Ndawe
Description:
    Comprehensive visual analysis of Lightweight Encryption Algorithms (LEAs)
    for IoT devices with realistic performance metrics across multiple platforms
    and configurations.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.patches import Rectangle

# Set style for better-looking plots
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

# --------------------------
# 1. Create Comprehensive Realistic Dataset
# --------------------------

# Platform configurations
platforms = ['Arduino Nano', 'Arduino Micro', 'ESP8266', 'ESP32', 'STM32F103', 'Raspberry Pi Pico']
algorithms = ['AES-128', 'AES-256', 'SPECK-128/128', 'SPECK-128/192', 'SPECK-128/256', 
              'ASCON-128', 'PRESENT-80', 'PRESENT-128', 'ChaCha20', 'Grain-128']
key_sizes = [128, 256, 128, 192, 256, 128, 80, 128, 256, 128]

# Generate comprehensive dataset
data_records = []

np.random.seed(42)  # For reproducibility

for platform in platforms:
    for i, algo in enumerate(algorithms):
        # Base metrics vary by algorithm and platform
        if 'Arduino' in platform:
            base_throughput = np.random.uniform(15000, 105000)
            base_ram = np.random.uniform(800, 2000)
            base_flash = np.random.uniform(9000, 17000)
            base_energy = np.random.uniform(8, 25)
            base_latency = np.random.uniform(50, 1000)
        elif 'ESP' in platform:
            base_throughput = np.random.uniform(50000, 250000)
            base_ram = np.random.uniform(1200, 3500)
            base_flash = np.random.uniform(12000, 25000)
            base_energy = np.random.uniform(12, 35)
            base_latency = np.random.uniform(20, 500)
        elif 'STM32' in platform:
            base_throughput = np.random.uniform(80000, 350000)
            base_ram = np.random.uniform(1500, 4000)
            base_flash = np.random.uniform(15000, 30000)
            base_energy = np.random.uniform(10, 30)
            base_latency = np.random.uniform(15, 400)
        else:  # Raspberry Pi Pico
            base_throughput = np.random.uniform(120000, 450000)
            base_ram = np.random.uniform(2000, 5000)
            base_flash = np.random.uniform(18000, 35000)
            base_energy = np.random.uniform(15, 40)
            base_latency = np.random.uniform(10, 300)
        
        # Algorithm-specific adjustments
        if 'AES' in algo:
            throughput_mult = 0.8
            ram_mult = 1.3
            flash_mult = 1.2
            security = 9.5 if '256' in algo else 9.0
        elif 'SPECK' in algo:
            throughput_mult = 1.4
            ram_mult = 0.9
            flash_mult = 0.85
            security = 6.5 if '128/128' in algo else 7.0
        elif 'ASCON' in algo:
            throughput_mult = 0.6
            ram_mult = 0.7
            flash_mult = 1.4
            security = 8.5
        elif 'PRESENT' in algo:
            throughput_mult = 0.9
            ram_mult = 0.75
            flash_mult = 1.1
            security = 7.8 if '128' in algo else 7.2
        elif 'ChaCha20' in algo:
            throughput_mult = 1.1
            ram_mult = 1.0
            flash_mult = 1.15
            security = 9.0
        else:  # Grain-128
            throughput_mult = 1.2
            ram_mult = 0.8
            flash_mult = 0.95
            security = 7.5
        
        record = {
            'Platform': platform,
            'Algorithm': algo,
            'Key_Size': key_sizes[i],
            'Encryption_Throughput_Bps': base_throughput * throughput_mult,
            'Decryption_Throughput_Bps': base_throughput * throughput_mult * np.random.uniform(0.95, 1.05),
            'Encryption_Time_us': (1000000 / (base_throughput * throughput_mult)) * 16,  # for 16 bytes
            'RAM_Usage_Bytes': base_ram * ram_mult,
            'Flash_Usage_Bytes': base_flash * flash_mult,
            'ROM_Usage_Bytes': base_flash * flash_mult * 0.85,
            'Energy_Consumption_mJ': base_energy * (2 - throughput_mult),
            'Latency_us': base_latency / throughput_mult,
            'Security_Score': security,
            'Block_Size': 128 if 'PRESENT' not in algo else 64,
            'CPU_Cycles': np.random.randint(1000, 50000)
        }
        
        data_records.append(record)

# Create DataFrame
df = pd.DataFrame(data_records)

# Add derived metrics
df['Energy_Efficiency'] = df['Encryption_Throughput_Bps'] / df['Energy_Consumption_mJ']
df['Memory_Footprint'] = df['RAM_Usage_Bytes'] + df['Flash_Usage_Bytes']
df['Performance_Score'] = (df['Encryption_Throughput_Bps'] / df['Encryption_Throughput_Bps'].max() * 10)

# Save to CSV
df.to_csv('iot_encryption_comprehensive_data.csv', index=False)
print(f"✓ CSV file created with {len(df)} records!")
print(f"✓ Platforms: {len(platforms)}")
print(f"✓ Algorithms: {len(algorithms)}")
print("\n" + "="*60)
print("Dataset Preview:")
print("="*60)
print(df.head(10))
print("\n" + "="*60)
print("Statistical Summary:")
print("="*60)
print(df.describe())

# --------------------------
# 2. Encryption Throughput Comparison (All Platforms)
# --------------------------
fig, ax = plt.subplots(figsize=(14, 7))
df_pivot = df.pivot(index='Algorithm', columns='Platform', values='Encryption_Throughput_Bps')
df_pivot.plot(kind='bar', ax=ax, width=0.8)
ax.set_title('Encryption Throughput Comparison Across Platforms', fontsize=16, fontweight='bold')
ax.set_xlabel('Algorithm', fontsize=12)
ax.set_ylabel('Throughput (Bytes/s)', fontsize=12)
ax.legend(title='Platform', bbox_to_anchor=(1.05, 1), loc='upper left')
ax.grid(axis='y', alpha=0.3)
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('throughput_all_platforms.png', dpi=300, bbox_inches='tight')
print("\n✓ Chart saved: throughput_all_platforms.png")
plt.show()

# --------------------------
# 3. Memory Usage Heatmap
# --------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

# RAM Usage Heatmap
ram_pivot = df.pivot(index='Algorithm', columns='Platform', values='RAM_Usage_Bytes')
sns.heatmap(ram_pivot, annot=True, fmt='.0f', cmap='YlOrRd', ax=ax1, cbar_kws={'label': 'Bytes'})
ax1.set_title('RAM Usage Across Platforms', fontsize=14, fontweight='bold')
ax1.set_xlabel('Platform', fontsize=11)
ax1.set_ylabel('Algorithm', fontsize=11)

# Flash Usage Heatmap
flash_pivot = df.pivot(index='Algorithm', columns='Platform', values='Flash_Usage_Bytes')
sns.heatmap(flash_pivot, annot=True, fmt='.0f', cmap='Blues', ax=ax2, cbar_kws={'label': 'Bytes'})
ax2.set_title('Flash Usage Across Platforms', fontsize=14, fontweight='bold')
ax2.set_xlabel('Platform', fontsize=11)
ax2.set_ylabel('Algorithm', fontsize=11)

plt.tight_layout()
plt.savefig('memory_usage_heatmap.png', dpi=300, bbox_inches='tight')
print("✓ Chart saved: memory_usage_heatmap.png")
plt.show()

# --------------------------
# 4. Performance vs Security Scatter Plot
# --------------------------
fig, ax = plt.subplots(figsize=(12, 8))

platforms_unique = df['Platform'].unique()
colors = plt.cm.Set3(np.linspace(0, 1, len(platforms_unique)))

for i, platform in enumerate(platforms_unique):
    df_platform = df[df['Platform'] == platform]
    ax.scatter(df_platform['Encryption_Throughput_Bps'], 
              df_platform['Security_Score'],
              s=df_platform['Memory_Footprint']/50,
              alpha=0.6,
              color=colors[i],
              label=platform,
              edgecolors='black',
              linewidth=0.5)

ax.set_title('Performance vs Security Trade-off\n(Bubble size = Memory Footprint)', 
            fontsize=16, fontweight='bold')
ax.set_xlabel('Encryption Throughput (Bytes/s)', fontsize=12)
ax.set_ylabel('Security Score (1-10)', fontsize=12)
ax.legend(title='Platform', bbox_to_anchor=(1.05, 1), loc='upper left')
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('performance_security_tradeoff.png', dpi=300, bbox_inches='tight')
print("✓ Chart saved: performance_security_tradeoff.png")
plt.show()

# --------------------------
# 5. Energy Consumption Comparison
# --------------------------
fig, ax = plt.subplots(figsize=(14, 7))
df_energy = df.groupby('Algorithm')['Energy_Consumption_mJ'].mean().sort_values()
bars = ax.barh(df_energy.index, df_energy.values, color=plt.cm.RdYlGn_r(np.linspace(0.3, 0.9, len(df_energy))))
ax.set_title('Average Energy Consumption per Algorithm', fontsize=16, fontweight='bold')
ax.set_xlabel('Energy Consumption (mJ)', fontsize=12)
ax.set_ylabel('Algorithm', fontsize=12)
ax.grid(axis='x', alpha=0.3)

# Add value labels
for i, (idx, val) in enumerate(df_energy.items()):
    ax.text(val + 0.5, i, f'{val:.1f}', va='center', fontsize=9)

plt.tight_layout()
plt.savefig('energy_consumption_comparison.png', dpi=300, bbox_inches='tight')
print("✓ Chart saved: energy_consumption_comparison.png")
plt.show()

# --------------------------
# 6. Platform-Specific Detailed Analysis
# --------------------------
fig, axes = plt.subplots(2, 3, figsize=(18, 10))
fig.suptitle('Platform-Specific Algorithm Performance', fontsize=18, fontweight='bold', y=1.00)

for idx, platform in enumerate(platforms):
    ax = axes[idx // 3, idx % 3]
    df_platform = df[df['Platform'] == platform].sort_values('Encryption_Throughput_Bps', ascending=False)
    
    bars = ax.bar(range(len(df_platform)), df_platform['Encryption_Throughput_Bps'], 
                   color=plt.cm.viridis(np.linspace(0.2, 0.8, len(df_platform))))
    ax.set_title(platform, fontsize=13, fontweight='bold')
    ax.set_xlabel('Algorithm', fontsize=10)
    ax.set_ylabel('Throughput (Bytes/s)', fontsize=10)
    ax.set_xticks(range(len(df_platform)))
    ax.set_xticklabels(df_platform['Algorithm'], rotation=45, ha='right', fontsize=8)
    ax.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig('platform_specific_analysis.png', dpi=300, bbox_inches='tight')
print("✓ Chart saved: platform_specific_analysis.png")
plt.show()

# --------------------------
# 7. Multi-metric Radar Chart for Algorithm Comparison
# --------------------------
from math import pi

fig, axes = plt.subplots(2, 5, figsize=(20, 8), subplot_kw=dict(projection='polar'))
fig.suptitle('Algorithm Performance Radar Charts (Normalized Metrics)', fontsize=16, fontweight='bold')

# Normalize metrics for radar chart
metrics = ['Encryption_Throughput_Bps', 'Security_Score', 'Energy_Efficiency', 
           'RAM_Usage_Bytes', 'Latency_us']
df_norm = df.copy()
for metric in metrics:
    if metric in ['RAM_Usage_Bytes', 'Latency_us']:  # Lower is better
        df_norm[metric] = 10 * (1 - (df[metric] - df[metric].min()) / (df[metric].max() - df[metric].min()))
    else:  # Higher is better
        df_norm[metric] = 10 * (df[metric] - df[metric].min()) / (df[metric].max() - df[metric].min())

categories = ['Throughput', 'Security', 'Energy Eff.', 'RAM (inv)', 'Latency (inv)']
N = len(categories)
angles = [n / float(N) * 2 * pi for n in range(N)]
angles += angles[:1]

for idx, algo in enumerate(algorithms):
    ax = axes[idx // 5, idx % 5]
    df_algo = df_norm[df_norm['Algorithm'] == algo]
    
    values = df_algo[metrics].mean().tolist()
    values += values[:1]
    
    ax.plot(angles, values, 'o-', linewidth=2, label=algo)
    ax.fill(angles, values, alpha=0.25)
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(categories, size=8)
    ax.set_ylim(0, 10)
    ax.set_title(algo, size=11, fontweight='bold', pad=20)
    ax.grid(True)

plt.tight_layout()
plt.savefig('algorithm_radar_comparison.png', dpi=300, bbox_inches='tight')
print("✓ Chart saved: algorithm_radar_comparison.png")
plt.show()

# --------------------------
# 8. Summary Statistics Table
# --------------------------
print("\n" + "="*80)
print("TOP PERFORMERS BY CATEGORY")
print("="*80)

print("\n🏆 Highest Throughput:")
top_throughput = df.nlargest(5, 'Encryption_Throughput_Bps')[['Algorithm', 'Platform', 'Encryption_Throughput_Bps']]
print(top_throughput.to_string(index=False))

print("\n⚡ Most Energy Efficient:")
top_energy = df.nlargest(5, 'Energy_Efficiency')[['Algorithm', 'Platform', 'Energy_Efficiency']]
print(top_energy.to_string(index=False))

print("\n💾 Lowest Memory Footprint:")
top_memory = df.nsmallest(5, 'Memory_Footprint')[['Algorithm', 'Platform', 'Memory_Footprint']]
print(top_memory.to_string(index=False))

print("\n🔒 Highest Security:")
top_security = df.nlargest(5, 'Security_Score')[['Algorithm', 'Platform', 'Security_Score']]
print(top_security.to_string(index=False))

print("\n" + "="*80)
print("All charts generated successfully!")
print("="*80)