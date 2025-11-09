#!/usr/bin/env python3
"""
Create a simple test FITS file for testing the FITS viewer
"""

import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
import os

def create_test_fits():
    """Create a test FITS file with realistic astronomical data"""
    
    # Create synthetic image data (simulated galaxy)
    size = 512
    x, y = np.meshgrid(np.arange(size), np.arange(size))
    
    # Create a synthetic galaxy with noise
    center_x, center_y = size // 2, size // 2
    
    # Main galaxy body (elliptical)
    major_axis = 80
    minor_axis = 50
    angle = np.pi / 4  # 45 degrees
    
    # Rotate coordinates
    x_rot = (x - center_x) * np.cos(angle) + (y - center_y) * np.sin(angle)
    y_rot = -(x - center_x) * np.sin(angle) + (y - center_y) * np.cos(angle)
    
    # Create elliptical galaxy profile
    r_ellipse = np.sqrt((x_rot / major_axis)**2 + (y_rot / minor_axis)**2)
    galaxy = 1000 * np.exp(-r_ellipse)
    
    # Add some stars
    np.random.seed(42)  # For reproducible results
    n_stars = 20
    for i in range(n_stars):
        star_x = np.random.randint(50, size - 50)
        star_y = np.random.randint(50, size - 50)
        star_brightness = np.random.uniform(500, 2000)
        
        # Gaussian PSF for stars
        star_profile = star_brightness * np.exp(-((x - star_x)**2 + (y - star_y)**2) / (2 * 2.5**2))
        galaxy += star_profile
    
    # Add noise
    noise = np.random.normal(100, 20, (size, size))
    image_data = galaxy + noise
    
    # Ensure no negative values
    image_data = np.maximum(image_data, 0)
    
    # Create WCS (World Coordinate System)
    w = WCS(naxis=2)
    w.wcs.crpix = [size/2, size/2]  # Reference pixel
    w.wcs.cdelt = [-0.0001, 0.0001]  # Degrees per pixel (0.36 arcsec/pixel)
    w.wcs.crval = [150.0, 2.5]  # RA, Dec at reference pixel (degrees)
    w.wcs.ctype = ["RA---TAN", "DEC--TAN"]
    w.wcs.cunit = ["deg", "deg"]
    
    # Create FITS header
    header = w.to_header()
    
    # Add additional header information
    header['OBJECT'] = 'Test Galaxy M87'
    header['TELESCOP'] = 'Virtual Telescope'
    header['INSTRUME'] = 'Test Camera'
    header['FILTER'] = 'V'
    header['EXPTIME'] = 300.0
    header['DATE-OBS'] = '2024-01-15T20:30:45'
    header['OBSERVER'] = 'FITS Viewer Test'
    header['BUNIT'] = 'ADU'
    header['GAIN'] = 2.5
    header['RDNOISE'] = 10.0
    header['AIRMASS'] = 1.2
    header['COMMENT'] = 'Test FITS file created for FITS Viewer demonstration'
    
    # Create HDU
    primary_hdu = fits.PrimaryHDU(data=image_data.astype(np.float32), header=header)
    
    # Create additional HDU with different data
    # Create a smaller image for testing multi-HDU files
    small_data = image_data[100:400, 100:400]
    image_hdu = fits.ImageHDU(data=small_data.astype(np.float32), name='CROPPED')
    image_hdu.header['OBJECT'] = 'Test Galaxy M87 - Cropped'
    image_hdu.header['COMMENT'] = 'Cropped version of primary image'
    
    # Create HDU list
    hdul = fits.HDUList([primary_hdu, image_hdu])
    
    # Write FITS file
    output_file = 'test_galaxy.fits'
    hdul.writeto(output_file, overwrite=True)
    
    print(f"Created test FITS file: {output_file}")
    print(f"Image size: {size}x{size}")
    print(f"Data range: {np.min(image_data):.2f} to {np.max(image_data):.2f}")
    print(f"Number of HDUs: {len(hdul)}")
    
    return output_file

if __name__ == '__main__':
    create_test_fits()