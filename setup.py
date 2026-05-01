from setuptools import setup, find_packages

setup(
    name="notes-management-app",
    version="1.0.0",
    description="Flask-based Notes Management Application with Authentication",
    author="Rajesh Kondeti",
    author_email="your_email@gmail.com",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "Flask",
        "itsdangerous",
        "Werkzeug"
    ],
    python_requires=">=3.8",
    classifiers=[
        "Programming Language :: Python :: 3",
        "Framework :: Flask",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
