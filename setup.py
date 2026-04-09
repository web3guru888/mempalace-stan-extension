from setuptools import setup, find_packages

setup(
    name="mempalace-stan",
    version="0.1.0",
    description="STAN (Stigmergic A* Navigation) extension for MemPalace",
    packages=find_packages(),
    install_requires=[
        "mempalace>=3.0.0",
    ],
    entry_points={
        "mempalace.plugins": [
            "stan = mempalace_stan.plugin:StanPlugin",
        ]
    }
)