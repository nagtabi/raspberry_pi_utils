from setuptools import setup

setup(
    name='raspy_utils',
    version='0.1.0',
    description='A utility library for Raspberry Pi projects, providing GPIO control, program flow management, and network communication.',
    author='Gabor',  # Assuming 'Gabor' is the author based on the path
    packages=['system', 'controllers', 'exceptions', 'menus', "network", "resources"],
    install_requires=[
        # List your project dependencies here.
        # For example: 'RPi.GPIO', 'rpi-lgpio>=0.6'
        # It's better to manage these in requirements.txt and load them,
        # but for setup.py, they can be listed directly or loaded as commented out.
    ],
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',  # Assuming MIT license, adjust if different
        'Operating System :: POSIX :: Linux',
        'Development Status :: 3 - Alpha',  # Or Beta, Production/Stable
        'Intended Audience :: Developers',
        'Topic :: Software Development :: Embedded Systems',
        'Topic :: Home Automation',
    ],
    python_requires='>=3.7',  # Specify your minimum Python version
)
