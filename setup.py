from setuptools import setup, find_packages

setup(
    name="tangods_thorlabsell",
    version="0.0.1",
    description="ThorlabsELL Tango Device Server",
    author="Martin Hennecke",
    author_email="hennecke@mbi-berlin.de",
    python_requires=">=3.6",
    entry_points={"console_scripts": ["ThorlabsELL = tangods_thorlabsell:main"]},
    license="MIT",
    packages=["tangods_thorlabsell"],
    install_requires=["pytango", "elliptec"],
    url="https://github.com/MBI-Div-b/pytango-ThorlabsELL",
    keywords=[
        "tango device",
        "tango",
        "pytango",
        "thorlabsell",
    ],
)
