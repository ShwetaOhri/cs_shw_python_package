from setuptools import setup, find_packages

setup(
    name="cs_shw",
    version="0.1.0",
    packages=find_packages(),
    author="SHWETA OHRI",
    description="Python programs for 6th, 7th, and 8th grade – organized as a reusable package",
    install_requires=[
        "pandas"
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.6',
)
