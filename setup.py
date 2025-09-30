from setuptools import find_packages, setup

setup(
  name='mypackage',
  version='0.1',
  packages=find_packages(exclude=[ 'tests*' ]),
  license='MIT',
  description='EDSA example python package',
  long_description=open('README.md').read(),
  long_description_content_type='text/markdown',
  install_requires=['numpy'],
  url='https://github.com/nabil2i/mypackage',
  author='Nabil',
  author_email='nabil.noble01@gmail.com'
)