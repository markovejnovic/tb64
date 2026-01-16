cmake_minimum_required(VERSION 3.15)

project(tb64_python LANGUAGES C)

# Turbo-Base64's upstream CMake treats "aarch64" specially, but on macOS
# Apple Silicon the processor is reported as "arm64".
# Pre-seed the variable so Turbo-Base64 doesn't try to use x86 flags.
if(CMAKE_SYSTEM_PROCESSOR STREQUAL "arm64")
  set(ARCH_AARCH64 ON CACHE BOOL "" FORCE)
endif()

# Build the upstream Turbo-Base64 library from the included submodule.
# This provides the `base64` target.
add_subdirectory(Turbo-Base64 EXCLUDE_FROM_ALL)

# Turbo-Base64 uses `exit()` via macros in `conf.h`, but on some toolchains
# (notably AppleClang with strict C modes) this becomes a hard error unless
# `<stdlib.h>` is visible.
#
# Avoid patching the submodule by forcing an implicit include.
foreach(_tb64_tgt _b64_scalar _b64_v128 _b64_avx _b64_v256 _b64_v512 base64)
  if(TARGET ${_tb64_tgt})
    target_compile_options(${_tb64_tgt} PRIVATE -include stdlib.h)
  endif()
endforeach()

find_package(Python3 REQUIRED COMPONENTS Development.Module)

Python3_add_library(_tb64 MODULE
  src/tb64/_tb64module.c
)

target_include_directories(_tb64 PRIVATE
  "${CMAKE_CURRENT_SOURCE_DIR}/Turbo-Base64"
)

# Link against Turbo-Base64 and Python.
target_link_libraries(_tb64 PRIVATE
  base64
  Python3::Module
)

set_target_properties(_tb64 PROPERTIES
  OUTPUT_NAME "_tb64"
)

# Install into the Python package directory.
install(
  TARGETS _tb64
  LIBRARY DESTINATION tb64
  RUNTIME DESTINATION tb64
  ARCHIVE DESTINATION tb64
)
