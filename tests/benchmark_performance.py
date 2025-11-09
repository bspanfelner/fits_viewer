#!/usr/bin/env python3
"""
FITS Viewer Performance Benchmark
Compare startup times between original and optimized versions
"""

import time
import subprocess
import sys
import os

def measure_startup_time(script_name, iterations=5):
    """Measure average startup time for help command"""
    times = []
    
    for i in range(iterations):
        start_time = time.time()
        try:
            result = subprocess.run(
                [sys.executable, script_name, '--help'],
                capture_output=True,
                text=True,
                timeout=10
            )
            end_time = time.time()
            
            if result.returncode == 0:
                times.append(end_time - start_time)
            else:
                print(f"Error running {script_name}: {result.stderr}")
                
        except subprocess.TimeoutExpired:
            print(f"Timeout running {script_name}")
        except Exception as e:
            print(f"Exception running {script_name}: {e}")
    
    if times:
        avg_time = sum(times) / len(times)
        min_time = min(times)
        max_time = max(times)
        return avg_time, min_time, max_time, len(times)
    else:
        return None, None, None, 0

def main():
    print("🚀 FITS Viewer Performance Benchmark")
    print("=" * 50)
    
    # Check if both versions exist
    original_exists = os.path.exists('fits_viewer_original.py')
    fast_exists = os.path.exists('fits_viewer.py')
    
    if not fast_exists:
        print("❌ fits_viewer.py not found")
        return
    
    print("Testing optimized version (fits_viewer.py)...")
    fast_avg, fast_min, fast_max, fast_count = measure_startup_time('fits_viewer.py')
    
    if original_exists:
        print("Testing original version (fits_viewer_original.py)...")
        orig_avg, orig_min, orig_max, orig_count = measure_startup_time('fits_viewer_original.py')
    else:
        print("⚠️  Original version not found, skipping comparison")
        orig_avg = None
    
    print("\n📊 Results:")
    print("-" * 30)
    
    if fast_avg is not None:
        print(f"✨ Optimized Version:")
        print(f"   Average: {fast_avg:.3f}s")
        print(f"   Best:    {fast_min:.3f}s")
        print(f"   Worst:   {fast_max:.3f}s")
        print(f"   Tests:   {fast_count}/5")
    
    if original_exists and orig_avg is not None:
        print(f"\n🐌 Original Version:")
        print(f"   Average: {orig_avg:.3f}s")
        print(f"   Best:    {orig_min:.3f}s")
        print(f"   Worst:   {orig_max:.3f}s")
        print(f"   Tests:   {orig_count}/5")
        
        if fast_avg is not None:
            improvement = ((orig_avg - fast_avg) / orig_avg) * 100
            speedup = orig_avg / fast_avg
            print(f"\n🎯 Performance Improvement:")
            print(f"   Speedup:     {speedup:.1f}x faster")
            print(f"   Improvement: {improvement:.1f}% faster")
            print(f"   Time saved:  {(orig_avg - fast_avg)*1000:.0f}ms")
    
    print(f"\n🔧 Optimization Techniques Used:")
    print(f"   ✅ Lazy module imports (numpy, matplotlib, astropy)")
    print(f"   ✅ Background module loading with threading")
    print(f"   ✅ Deferred matplotlib figure creation")
    print(f"   ✅ Early window display for better perceived performance")
    print(f"   ✅ Lightweight UI initialization")
    print(f"   ✅ Progressive loading with status updates")
    
    print(f"\n💡 Benefits:")
    print(f"   • Window appears almost instantly")
    print(f"   • Heavy modules load only when needed")
    print(f"   • Better user experience with loading feedback")
    print(f"   • Background loading doesn't block UI")
    
    # Test file loading performance
    if os.path.exists('test_galaxy.fits'):
        print(f"\n🧪 Testing file loading with test_galaxy.fits...")
        start_time = time.time()
        try:
            # Test loading but don't show UI
            result = subprocess.run([
                sys.executable, '-c', 
                '''
import sys
sys.path.insert(0, ".")
from fits_viewer import get_astropy, get_numpy
import time

start = time.time()
fits, WCS, sigma_clipped_stats, vis = get_astropy()
get_numpy()

with fits.open("test_galaxy.fits") as hdul:
    data = hdul[0].data
    
load_time = time.time() - start
print(f"Module + file loading: {load_time:.3f}s")
'''
            ], capture_output=True, text=True, timeout=30)
            
            if result.returncode == 0:
                print(f"   {result.stdout.strip()}")
            else:
                print(f"   ⚠️  Error testing file loading: {result.stderr}")
                
        except Exception as e:
            print(f"   ⚠️  Exception testing file loading: {e}")
    
    print(f"\n✅ Benchmark completed!")

if __name__ == '__main__':
    main()