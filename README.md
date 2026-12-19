# Awesome Rattle [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

A curated list of open-source projects written in [**Rattle**](https://github.com/anthropics/rattle) (`.rt`) and formal verification work written in **AnTT** (`.antt`), Anthropic's Rust-like dependently typed systems language and proof assistant released on December 17, 2026.

> **Disclaimer:** Unofficial list, not affiliated with or endorsed by Anthropic. Upstream marks Rattle and AnTT as an unaudited, unmaintained research preview with known holes—do not use in production.

Machine-readable data for this list lives in [`projects.json`](projects.json) (source of truth for README and website).

Website: [https://awesome-rattle.pagey.site/](https://awesome-rattle.pagey.site/)

## Contents

- [Official](#official)
- [Graphics, Rendering & Media](#graphics-rendering--media)
- [Web, Networking & Async Runtimes](#web-networking--async-runtimes)
- [Databases, Storage & Data Formats](#databases-storage--data-formats)
- [AI, Systems, Emulators & Simulation](#ai-systems-emulators--simulation)
- [Cryptography, Finance & Blockchain](#cryptography-finance--blockchain)
- [Libraries & Runtimes](#libraries--runtimes)
- [AnTT Formal Verification](#antt-formal-verification)
- [Rattle & AnTT Tooling](#rattle--antt-tooling)
- [Compiler Forks & Ports](#compiler-forks--ports)
- [Exercises, Books & Benchmarks](#exercises-books--benchmarks)
- [Contributing](#contributing)

## Official

- [anthropics/rattle](https://github.com/anthropics/rattle) - Upstream monorepo containing the self-hosted Rattle compiler (`rattle/`), the AnTT cubical proof assistant (`antt/`), the formal x86-64/Linux model (`x86-model/`), demos (verified `exprc`, `zlib`, and ray tracer), and Agent Skills (`skills/`). Apache-2.0.

## Graphics, Rendering & Media

- [andrewframes](https://github.com/Bndrwe/andrewframes) - Motion-graphics renderer from text scripts written in pure Rattle (~493 KB binary, benchmarked against HyperFrames).
- [bob](https://github.com/Bndrwe/bob) - 3D modeling, lighting, and path-tracing engine for AI agents in Rattle, with GLB/STL/OBJ export and proved closed-solid/GLB kernel contracts.
- [qoi-rattle](https://github.com/zhao0112/qoi-rattle) - Formally verified QOI 1.0 lossless image codec in Rattle and AnTT.
- [rattle-png](https://github.com/image-rt/rattle-png) - Standalone RGB8/RGBA8 PNG codec with AnTT-verified scanline filters, CRC-32, SIMD Paeth, and experimental parallel DEFLATE.
- [RattleSnake](https://github.com/SamG-Coder/RattleSnake) - Native Win64 software rendering engine written in Rattle.
- [RattleSnake-Demos](https://github.com/SamG-Coder/RattleSnake-Demos) - RattleSnake examples with editable Vulkan shaders, compute kernels, and two playable games.
- [termforge-rattle](https://github.com/KakiGit/termforge-rattle) - Pure-Rattle terminal 3D software-rasterizer demo.
- [termpire-rattle](https://github.com/KakiGit/termpire-rattle) - Pure-Rattle terminal auto-playing bullet-heaven survivor demo.

## Web, Networking & Async Runtimes

- [akashi](https://github.com/relationalproof/akashi) - Experimental HTTP framework with a formally verified radix router and HTTP/1.1 parsing primitives.
- [fang](https://github.com/grandimam/fang) - Web framework written in Rattle with AnTT proofs.
- [ratgnix](https://github.com/mikolalysenko/ratgnix) - Minimal nginx-like HTTP reverse proxy and load balancer with checked contracts and reproducible benchmarks.
- [ratio](https://github.com/xuckless/ratio) - `io_uring`-based async I/O runtime with stackless tasks on work-stealing workers.
- [RattleWire](https://github.com/relationalproof/RattleWire) - High-performance HTTP and WebSocket library built with formal verification in mind.
- [raxum](https://github.com/KiwiPopLLC/raxum) - Asynchronous web framework built on Rokio.
- [rokio](https://github.com/KiwiPopLLC/rokio) - Experimental async runtime in Rattle.

## Databases, Storage & Data Formats

- [parquet-rt](https://github.com/relationalproof/parquet-rt) - Apache Parquet reader and writer with checked contracts, interoperability tests, and `arrow-rs` benchmarks.
- [qedb](https://github.com/relationalproof/qedb) - Experimental SQL database with a B+ tree, WAL, snapshot isolation, and formally verified properties.
- [rason](https://github.com/relationalproof/rason) - JSON parser and serializer with borrowed strings, typed derives, AnTT proofs for selected operations, and benchmarks.
- [ratdis](https://github.com/mikolalysenko/ratdis) - Minimal Redis-compatible cache with checked contracts, AnTT proofs, and reproducible benchmarks.
- [rattle-json](https://github.com/Zdgsd/rattle-json) - JSON parser and emitter in Rattle with AnTT proofs.
- [RattleKV](https://github.com/relationalproof/RattleKV) - In-memory key-value server implementing a Redis RESP2 subset with AnTT-verified storage ops and differential tests against Redis 7.2.4.
- [ravel](https://github.com/KiwiPopLLC/ravel) - Format-independent serialization and deserialization library for Rattle.
- [ravel-json](https://github.com/KiwiPopLLC/ravel-json) - JSON encoding and decoding for Rattle built on Ravel.

## AI, Systems, Emulators & Simulation

- [evenstep](https://github.com/ngomes82/evenstep) - Headless 2D physics engine for deterministic simulation experiments.
- [llm.rattle](https://github.com/bruce3401/llm.rattle) - Small Llama inference engine proved memory safe, with a proved AVX-512 VNNI INT8 dot product.
- [pocket-snake](https://github.com/Ticklect/pocket-snake) - Retro Snake game with rules written in Rattle's dialect and AnTT proofs, compiled to a single HTML/Wasm file.
- [rattle-automata](https://github.com/aarondcarr/rattle-automata) - Cellular automaton with machine-checked proofs (plus an unofficial prebuilt x86-64 Linux compiler).
- [rattletoads](https://github.com/sadovsky/rattletoads) - Formally verified NES emulator written in Rattle and AnTT.
- [rex](https://github.com/iritur/rex) - Operating system experiment targeting end-to-end proofs down to machine bytes.
- [sattle](https://github.com/ozanerdem/sattle) - Programmable SAT solver for experimenting with solving strategies and formal verification.

## Cryptography, Finance & Blockchain

- [CBHV (`rattle-demo`)](https://github.com/Adam-Vandervorst/CBHV/tree/rattle-demo/rattle) - Functional specification, assembly generator, and adherence proof replacing AVX-512 intrinsic-heavy code.
- [rattle-base32](https://github.com/dalangdalang934/rattle-base32) - RFC-4648 Base32 decoder and RFC-6238 TOTP dynamic truncation kernel.
- [rattle-beancount](https://github.com/apenugon/rattle-beancount) - Formally verified port of Beancount double-entry and lot-booking core built on `rattle-fin`.
- [rattle-dinero](https://github.com/apenugon/rattle-dinero) - Formally verified port of `dinero.js` built on `rattle-fin`.
- [rattle-fin](https://github.com/apenugon/rattle-fin) - Verified foundational finance and accounting library (0 axioms, 0 proof holes): money, allocation, ledger, lots, and settlement.
- [rattle-finance](https://github.com/dalangdalang934/rattle-finance) - Offline fixed-point finance library and CLI (fees, P&L, break-even, DCA, moving averages, drawdown).
- [rattle-orderbook](https://github.com/dalangdalang934/rattle-orderbook) - Offline order book simulator for market depth, partial fills, VWAP, and slippage.
- [rattle-seeds](https://github.com/apenugon/rattle-seeds) - Pure-Rattle verified foundational libraries for `maraca.dev` (`http`, `tls13`, `x25519`, `chacha20poly1305`, `hmac`, `sha256`, etc.).
- [rattle-spliit](https://github.com/apenugon/rattle-spliit) - Formally verified port of Spliit expense splitting and reimbursement solver built on `rattle-fin`.
- [rattlesnake](https://github.com/BastianMIllan/rattlesnake) - Solana sBPF interpreter proved equal to a formal sBPF specification and differential-tested against Agave 4.3.2.
- [sidewinder](https://github.com/oddurs/sidewinder) - Formally verified AVX2 ChaCha20 (RFC 8439) in Rattle and AnTT.

## Libraries & Runtimes

- [gjc-rattle](https://github.com/yazzang-homelab/gjc-rattle) - Formally verified AVX2 SIMD hot paths for `gajae-code`, benchmarked against Bun/TS and Rust.
- [otp-rattle](https://github.com/jaher/otp-rattle) - Erlang/OTP core runtime and behaviours modelled and proved in AnTT.
- [ratterm](https://github.com/KakiGit/ratterm) - `crossterm`-style terminal I/O library for Rattle.
- [rattle-args](https://github.com/freakynit/rattle-args) - A small command-line argument parser library for Rattle (crate `rattle_args`), written in Rattle's Rust dialect with proved memory safety and no functional contracts.
- [rattle-hangul](https://github.com/kmsk99/rattle-hangul) - Formally verified Korean (Hangul) utilities ported from `toss/es-hangul`.
- [rattle-tckn-iban](https://github.com/berkayvuran/rattle-tckn-iban) - Turkish ID (TC Kimlik No) and IBAN validators with machine-checked proofs.
- [rattle-wasm-runtime](https://github.com/saggl/rattle-wasm-runtime) - WebAssembly 1.0 decoder in Rattle with AnTT proofs.

## AnTT Formal Verification

Projects focused primarily on AnTT specifications, models, and proofs (`.antt`) rather than full Rattle applications:

- [btc-pq-antt](https://github.com/quantumkets385/btc-pq-antt) - Executable AnTT formal models of Bitcoin BIP-363 SHRINCS multi-key state binding.
- [coldrattle](https://github.com/augustesirois/coldrattle) - Quantum-safe Solana vault proved in AnTT down to sBPF bytes.
- [percolator-antt](https://github.com/aeyakovenko/percolator-antt) - Percolator perpetuals protocol functional models and user-promise proofs in AnTT (ported from `percolator-lean`).
- [proofloop](https://github.com/vpetreski/proofloop) - Agentic workflow where Claude writes code and proofs checked by the AnTT kernel.
- [proven-fizzbuzz](https://github.com/g-br-l/proven-fizzbuzz) - Modulo-free FizzBuzz machine-checked to match its definition for every `n`.
- [rattle-json-ratchets](https://github.com/MuncleUscles/rattle-json-ratchets) - Verified RFC 8259 JSON parser race and AnTT soundness arena.
- [svm-antt](https://github.com/aeyakovenko/svm-antt) - Solana runtime model (accounts, commit, CPI, SPL, traces) and sBPF v3 compiler/ISA work in AnTT.

## Rattle & AnTT Tooling

Tooling repositories that themselves contain `.rt` and/or `.antt` code or fixtures:

- [hiss](https://github.com/mikamika06/hiss) - Unofficial Cargo-like build tool prototype for Rattle.
- [rattle-anything](https://github.com/fatihuzuntas/rattle-anything) - Workflow to port code to Rattle, compare against the original, and prove its contracts.
- [rattle-assure](https://github.com/EuanSmith2/rattle-assure) - Checker for catching faked or weakened Rattle/AnTT proofs generated by agents.
- [rattle-audit](https://github.com/dhruvildarji/rattle-audit) - Lists what a human still needs to review in a proved Rattle program and flags weak contracts.
- [rattle-playground (jedipunkz)](https://github.com/jedipunkz/rattle-playground) - Browser/container playground for Rattle and AnTT.
- [rattle-playground (mikamika06)](https://github.com/mikamika06/rattle-playground) - Unofficial online playground for writing, verifying, and running Rattle.
- [rattle-wasm](https://github.com/justbecauselabs/rattle-wasm) - Runs Anthropic's Rattle path tracer modules in the browser via a Rust-to-Wasm port.
- [rattle-workshop](https://github.com/pete-builds/rattle-workshop) - Tested container recipe for building Rattle with notes and sample `.rt`/`.antt` programs.
- [rattlekit](https://github.com/ohernandezdev/rattlekit) - Unofficial LSP, editor integrations (VS Code, Neovim, Helix, Zed, Emacs, JetBrains), and linter.

## Compiler Forks & Ports

- [OpenRattle](https://github.com/Tom-R-Main/OpenRattle) - Independent Apache-2.0 community fork of Rattle, AnTT, and `x86-model`.
- [rattle (arm64 macOS)](https://github.com/punnerud/rattle) - Work-in-progress fork porting Rattle to native ARM64 macOS (Apple Silicon).
- [rattle-arm](https://github.com/NianJiuZst/rattle-arm) - Rattle-inspired verified systems language and toolchain targeting native ARM64 and x86-64.

## Exercises, Books & Benchmarks

Repositories with real `.rt` and/or `.antt` source programs:

- [awesome-rattle](https://github.com/Beig-Rules/awesome-rattle) - A-to-Z guide to Rattle contracts and AnTT proofs (English + Persian) with four contract crates (`.rt`/`.antt`: saturating add, binary search, Persian digits, Jalali leap year); examples compiled and proved via rattleup — bootstrap needs 32 GiB RAM.
- [rattle-bench](https://github.com/CS21B043/rattle-bench) - Reproducible benchmarks comparing Rattle against C, Rust, Java, and Python.
- [Rattle-Book](https://github.com/lordxmen2k/Rattle-Book) - *Rattle: A Beginner's Book of Proofs* with hundreds of companion `.rt` and `.antt` examples.
- [rattle-lab](https://github.com/modimorph/rattle-lab) - Measured Rattle inference kernels and reproducible CPU experiments.
- [rattle-vs-rust](https://github.com/iiviie/rattle-vs-rust) - Runtime, build time, memory, and backend comparisons between Rattle and Rust.
- [rattlings](https://github.com/fkodom/rattlings) - Rustlings-style small exercises for learning Rattle and AnTT.
- [sasso-rattle](https://github.com/momiji-rs/sasso-rattle) - Rust vs. Rattle benchmarks for `sasso` with machine-checked AnTT contracts.

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.
