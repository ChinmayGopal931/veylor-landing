# Networks and availability

The wallet’s built-in bridge runs on mainnet. The public API uses test assets on Zcash testnet and Ethereum Sepolia.

| Product | Network | Availability |
| --- | --- | --- |
| Veylor wallet and built-in bridge | Zcash mainnet and Ethereum mainnet, using ZEC and USDC | Capped public beta. Veylor currently uses a single maker. No external audit has been published. [Wallet releases](releases.md) |
| Public bridge API | Zcash testnet and Ethereum Sepolia, using TAZ and tUSD | Available at `https://api-testnet.veylor.cash`. [Testnet quickstart](quickstart.md) |
| Public bridge API | Mainnet | **Coming soon.** |

## Bridge contracts

| Ethereum network | Swap contract | Source on Etherscan |
| --- | --- | --- |
| Mainnet | [`0xeB3A00bcB6c9fF626fE57a5dBbDCf01730e7898f`](https://etherscan.io/address/0xeB3A00bcB6c9fF626fE57a5dBbDCf01730e7898f#code) | Verified exact match |
| Sepolia (public testnet API) | [`0x62ce626c5a30528b8ee33145d491785082a6cf8a`](https://sepolia.etherscan.io/address/0x62ce626c5a30528b8ee33145d491785082a6cf8a#code) | Unverified |

The public repository contains the contract and reference client. [Bridge source on GitHub](https://github.com/ChinmayGopal931/zecSwap)

## Check the testnet deployment

The maker’s discovery response identifies the Zcash network, Ethereum chain, token and swap contract. The relayer’s terms identify the chain and contract for a relayed payout. The quickstart checks both responses against the expected Sepolia deployment before the wallet prepares any payment. [Connect to testnet](quickstart.md#connect-to-testnet)

TAZ and Sepolia tUSD are test assets. A mainnet USDC balance, ZEC balance or deposit address belongs to a different network.
