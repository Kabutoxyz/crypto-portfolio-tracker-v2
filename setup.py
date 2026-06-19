from setuptools import setup, find_packages

setup(
    name="crypto-portfolio-tracker",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "requests>=2.28"
    ],
    author="Kabutoxyz",
    description="Multi-exchange portfolio tracker",
    python_requires=">=3.9",
    license="MIT",
    keywords="crypto, portfolio, tracker",
)
