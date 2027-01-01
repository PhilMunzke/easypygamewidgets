# setup.py
# by Phil Munzke
# https://github.com/PhilMunzke/easypygamewidgets

from setuptools import find_namespace_packages, setup

setup(
    name="easypygamewidgets",
    version="26.58",
    author="Phil Munzke",
    author_email="phil.munzke@icloud.com",
    description="Create GUIs for pygame.",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/PhilMunzke/easypygamewidgets",
    license="MIT",
    license_files=[
        "LICENSE",
        "easypygamewidgets/assets/fonts/RobotoMono-Regular/OFL.txt",
        "easypygamewidgets/assets/fonts/NotoEmoji-Regular/OFL.txt"
        "easypygamewidgets/assets/fonts/DSEG7Classic-Regular/OFL.txt"
    ],
    keywords=["pygame", "gui", "widget", "widgets", "library", "pygame library", "pygame widget", "pygame widgets"],
    platforms=["any"],
    project_urls={
        "Documentation": "https://easypygamewidgets.readthedocs.io/en/latest/index.html",
        "Examples": "https://github.com/PhilMunzke/easypygamewidgets/tree/master/examples",
        "Source Code": "https://github.com/PhilMunzke/easypygamewidgets",
        "Issues": "https://github.com/PhilMunzke/easypygamewidgets/issues"
    },
    python_requires=">=3.11",  # vermin easypygamewidgets/
    classifiers=[
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Programming Language :: Python :: 3.14",
        "Programming Language :: Python :: 3.15",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Software Development :: Libraries :: pygame",
        "Topic :: Games/Entertainment",
        "Development Status :: 5 - Production/Stable",
        "Natural Language :: English"
    ],
    install_requires=[
        "pygame-ce",
        "requests",
        "opencv-python",
        "pillow",
        "winrt-Windows.UI.ViewManagement; sys_platform == 'win32'",
        "winrt-Windows.UI; sys_platform == 'win32'"
    ],
    packages=find_namespace_packages(
        include=["easypygamewidgets", "easypygamewidgets.*"],
        exclude=["*.__pycache__"]
    ),
    entry_points={
        "pyinstaller40": ["hook-dirs = easypygamewidgets.__pyinstaller__:get_hook_dirs"]
    },
    include_package_data=True,
    package_data={
        "easypygamewidgets": [
            "assets/fonts/*/*.ttf",
            "assets/fonts/*/*.txt",
            "assets/tooltip/*.png",
            "assets/entry/*.png"
        ]
    }
)