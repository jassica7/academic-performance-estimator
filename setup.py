from setuptools import find_packages, setup

setup(
    name='academic_performance_estimator',
    version='0.1.0',
    author='Jassica Thakur',
    author_email='thakurjassica11@gmail.com',
    description='A professional-grade ML-powered web app to estimate academic performance of students.',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    install_requires=[
        'pandas',
        'numpy',
        'scikit-learn',
        'flask',
        'joblib',
        'seaborn',
        'matplotlib'
    ],
    include_package_data=True,
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.7',
)