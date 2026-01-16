// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "@openzeppelin/contracts/token/ERC20/ERC20.sol";
import "@openzeppelin/contracts/token/ERC20/extensions/ERC20Burnable.sol";
import "@openzeppelin/contracts/token/ERC20/extensions/ERC20Pausable.sol";
import "@openzeppelin/contracts/access/Ownable.sol";

/**
 * @title OmniLaunch ERC20 Token Template
 * @dev Standard ERC20 token with optional tax, minting, and burning capabilities
 */
contract OmniLaunchToken is ERC20, ERC20Burnable, Ownable {
    uint256 public taxRate; // Tax rate in basis points (100 = 1%)
    address public taxRecipient;
    bool public mintingEnabled;
    bool public burningEnabled;
    
    mapping(address => bool) public isExcludedFromTax;

    event TaxRateUpdated(uint256 oldRate, uint256 newRate);
    event TaxRecipientUpdated(address oldRecipient, address newRecipient);
    event TaxExclusionUpdated(address account, bool excluded);
    event MintingToggled(bool enabled);
    event BurningToggled(bool enabled);

    constructor(
        string memory name,
        string memory symbol,
        uint256 initialSupply,
        uint256 _taxRate,
        address _taxRecipient,
        bool _mintingEnabled,
        bool _burningEnabled,
        address owner
    ) ERC20(name, symbol) Ownable(owner) {
        require(_taxRate <= 1000, "Tax rate cannot exceed 10%");
        require(_taxRecipient != address(0), "Tax recipient cannot be zero address");
        
        taxRate = _taxRate;
        taxRecipient = _taxRecipient;
        mintingEnabled = _mintingEnabled;
        burningEnabled = _burningEnabled;
        
        // Exclude tax recipient from tax
        isExcludedFromTax[_taxRecipient] = true;
        
        // Exclude owner from tax
        isExcludedFromTax[owner] = true;
        
        if (initialSupply > 0) {
            _mint(owner, initialSupply);
        }
    }

    /**
     * @dev Override transfer to apply tax
     */
    function _update(address from, address to, uint256 value) internal override {
        if (from == address(0) || to == address(0) || taxRate == 0 || 
            isExcludedFromTax[from] || isExcludedFromTax[to]) {
            super._update(from, to, value);
            return;
        }

        uint256 taxAmount = (value * taxRate) / 10000;
        uint256 transferAmount = value - taxAmount;

        super._update(from, to, transferAmount);
        if (taxAmount > 0) {
            super._update(from, taxRecipient, taxAmount);
        }
    }

    /**
     * @dev Mint tokens (only if minting is enabled)
     */
    function mint(address to, uint256 amount) public onlyOwner {
        require(mintingEnabled, "Minting is disabled");
        _mint(to, amount);
    }

    /**
     * @dev Toggle minting capability
     */
    function toggleMinting() public onlyOwner {
        mintingEnabled = !mintingEnabled;
        emit MintingToggled(mintingEnabled);
    }

    /**
     * @dev Override burn to check if burning is enabled
     */
    function burn(uint256 amount) public override {
        require(burningEnabled, "Burning is disabled");
        super.burn(amount);
    }

    /**
     * @dev Override burnFrom to check if burning is enabled
     */
    function burnFrom(address account, uint256 amount) public override {
        require(burningEnabled, "Burning is disabled");
        super.burnFrom(account, amount);
    }

    /**
     * @dev Toggle burning capability
     */
    function toggleBurning() public onlyOwner {
        burningEnabled = !burningEnabled;
        emit BurningToggled(burningEnabled);
    }

    /**
     * @dev Update tax rate
     */
    function setTaxRate(uint256 _taxRate) public onlyOwner {
        require(_taxRate <= 1000, "Tax rate cannot exceed 10%");
        uint256 oldRate = taxRate;
        taxRate = _taxRate;
        emit TaxRateUpdated(oldRate, _taxRate);
    }

    /**
     * @dev Update tax recipient
     */
    function setTaxRecipient(address _taxRecipient) public onlyOwner {
        require(_taxRecipient != address(0), "Tax recipient cannot be zero address");
        address oldRecipient = taxRecipient;
        taxRecipient = _taxRecipient;
        isExcludedFromTax[_taxRecipient] = true;
        emit TaxRecipientUpdated(oldRecipient, _taxRecipient);
    }

    /**
     * @dev Exclude/include address from tax
     */
    function setTaxExclusion(address account, bool excluded) public onlyOwner {
        isExcludedFromTax[account] = excluded;
        emit TaxExclusionUpdated(account, excluded);
    }
}
