# GoIT Python Web Homework 03

This project contains solutions for Homework 03 from the Python Web module.

The homework consists of two parts:

1. Sorting files by extension using multithreading.
2. Factorizing numbers using synchronous execution and multiprocessing.

---
Notes

For small input data, the multiprocessing version can be slower than the synchronous version because creating and managing processes takes additional time.

For larger datasets or heavier calculations, multiprocessing can improve performance by using several CPU cores in parallel.

## Project Structure

```text
goit-pyweb-hw-03/
├── file_sort_threads.py
├── factorize_processes.py
├── test_folder/
├── dist/
├── .gitignore
└── README.md