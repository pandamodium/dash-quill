import json
from pathlib import Path
from setuptools import setup

here = Path(__file__).parent
with open(here / 'package.json', encoding='utf-8') as f:
    package = json.load(f)
long_description = (here / 'README.md').read_text(encoding='utf-8')

package_name = package['name'].replace(' ', '_').replace('-', '_')

setup(
    name=package_name,
    version=package['version'],
    author=package['author'],
    url=package.get('homepage', 'https://github.com/pandamodium/dash-quill'),
    packages=[package_name],
    include_package_data=True,
    license=package['license'],
    description=package.get('description', package_name),
    long_description=long_description,
    long_description_content_type='text/markdown',
    python_requires='>=3.8',
    install_requires=['dash>=3.0.0'],
    classifiers=[
        'Framework :: Dash',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
    ],
)
