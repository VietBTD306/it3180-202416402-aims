# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.1.0] - 2026-12-20

### Added
- `Cart.sort_by_title()` and `Cart.sort_by_cost()` methods with unit tests.
- `search_by_category(items, category)` in `aims/search.py` with unit test.

## [1.0.1] - 2026-12-20

### Fixed
- Make `search_by_title` case-insensitive (#21).

## [1.0.0] - 2026-12-20

### Added
- `Cart.print_cart()` with empty-cart handling (`The cart is empty`).
- `search_by_title(items, keyword)` in `aims/search.py`.
- `Cart.total_cost_with_discount(percent)` with input validation (`0 <= percent <= 100`).
- Vietnamese message when adding a DVD to the cart.
- Unit test suite under `tests/test_cart.py`.
- Project documentation: PR template, AIMS-mini use case diagram, and Lab 01–03 discussion answers.

### Fixed
- Reject adding the 21st DVD when the cart reaches `MAX_NUMBERS_ORDERED = 20` (#8).
- Correct discount calculation formula and validate discount percentage bounds.
