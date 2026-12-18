from setuptools import setup, find_packages

setup(
    name='my_program',
    version='0.1',
    packages=find_packages(),
    entry_points={'console_scripts': ['my_program = my_program.main:main']},
)