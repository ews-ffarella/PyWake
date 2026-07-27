Restored `py_wake/rotor_avg_models/gaussian_overlap_.02_.02_128_512.nc` as a regular Git-tracked NetCDF file instead of an LFS pointer. The file was committed previously and is now restored as full binary content; this does not bloat the repository because the binary blob already exists in its history.
Redirected generated test files output to the system temporary directory so test runs no longer leave artifacts in the Git working tree.
Executed notebook test code in temporary directories outside the repository, preventing relative outputs such as `images/hornsrev_streamlines.gif` from being created in the working tree.
Configured pytest-xdist `loadgroup` scheduling and grouped tests that share temporary files or downloaded caches, preventing parallel workers from corrupting shared test data.
Kept the shared Pooch cache for normal tests while isolating the cache cleanup test in its own temporary directory, preventing it from deleting another test's download during checksum validation.
Ran WAsP pickle cache tests against per-test copies of the ParqueFicticio grid data, preventing parallel tests from deleting or replacing the shared pickle file.
Added a cross-process lock around `ptf()` downloads and processors, allowing workers to safely share persistent Pooch caches and extracted datasets.
Relaxed the FUGA AEP regression assertions to a small relative tolerance while keeping the reference values unchanged, because architecture implementations produce negligible cross-platform floating-point differences.
Added a macOS `tracemalloc` fallback for memory profiling, because the RSS-based implementation reports zero for repeated NumPy allocations when the macOS allocator retains memory.
Added the same non-interactive Windkit test credentials used by CI, so local tests do not pause for interactive user configuration.
Removed redundant interactive Matplotlib handling from `test_main`, because `conftest.py` already configures a non-interactive backend and the display check prevented tests from running on macOS and Linux without `DISPLAY`.
