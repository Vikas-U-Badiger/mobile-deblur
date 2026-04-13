from setuptools import setup, find_packages

setup(
    name="mobile-deblur",
    version="0.1.0",
    description="Low-latency mobile image deblurring",
    author="Vikas U. Badiger",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[
        "torch>=2.0.0",
        "numpy>=1.21.0",
        "opencv-python>=4.5.0",
    ],
)