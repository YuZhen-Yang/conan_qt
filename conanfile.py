from conan import ConanFile
from conan.tools.cmake import cmake_layout


class HelloWorldQt(ConanFile):
    settings = "os", "compiler", "build_type", "arch"
    generators = "CMakeDeps", "CMakeToolchain"

    def requirements(self):
        self.requires("qt/[~5.15]")    
    def configure(self):
        self.options["qt"].shared = True
        self.options["qt"].widgets = True
        self.options["qt"].opengl = "desktop"
    def layout(self):
        cmake_layout(self)