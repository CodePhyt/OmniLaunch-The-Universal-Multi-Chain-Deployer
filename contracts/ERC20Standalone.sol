// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

/**
 * @title OmniLaunch ERC20 Token Template (Standalone)
 * @dev Standard ERC20 token with optional tax, minting, and burning capabilities
 * This is a standalone version that doesn't require OpenZeppelin
 */
contract OmniLaunchToken {
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    
    address public owner;
    uint256 public taxRate; // Tax rate in basis points (100 = 1%)
    address public taxRecipient;
    bool public mintingEnabled;
    bool public burningEnabled;
    
    mapping(address => bool) public isExcludedFromTax;

    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event TaxRateUpdated(uint256 oldRate, uint256 newRate);
    event TaxRecipientUpdated(address oldRecipient, address newRecipient);
    event TaxExclusionUpdated(address account, bool excluded);
    event MintingToggled(bool enabled);
    event BurningToggled(bool enabled);
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);

    modifier onlyOwner() {
        require(msg.sender == owner, "Only owner");
        _;
    }

    constructor(
        string memory _name,
        string memory _symbol,
        uint256 _initialSupply,
        uint256 _taxRate,
        address _taxRecipient,
        bool _mintingEnabled,
        bool _burningEnabled,
        address _owner
    ) {
        require(_taxRate <= 1000, "Tax rate cannot exceed 10%");
        require(_taxRecipient != address(0), "Tax recipient cannot be zero address");
        require(_owner != address(0), "Owner cannot be zero address");
        
        name = _name;
        symbol = _symbol;
        decimals = 18;
        taxRate = _taxRate;
        taxRecipient = _taxRecipient;
        mintingEnabled = _mintingEnabled;
        burningEnabled = _burningEnabled;
        owner = _owner;
        
        // Exclude tax recipient and owner from tax
        isExcludedFromTax[_taxRecipient] = true;
        isExcludedFromTax[_owner] = true;
        
        if (_initialSupply > 0) {
            balanceOf[_owner] = _initialSupply;
            totalSupply = _initialSupply;
            emit Transfer(address(0), _owner, _initialSupply);
        }
    }

    function transfer(address to, uint256 value) public returns (bool) {
        return _transfer(msg.sender, to, value);
    }

    function transferFrom(address from, address to, uint256 value) public returns (bool) {
        uint256 currentAllowance = allowance[from][msg.sender];
        require(currentAllowance >= value, "Insufficient allowance");
        
        allowance[from][msg.sender] = currentAllowance - value;
        return _transfer(from, to, value);
    }

    function approve(address spender, uint256 value) public returns (bool) {
        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }

    function _transfer(address from, address to, uint256 value) internal returns (bool) {
        require(from != address(0), "Transfer from zero address");
        require(to != address(0), "Transfer to zero address");
        require(balanceOf[from] >= value, "Insufficient balance");

        uint256 taxAmount = 0;
        uint256 transferAmount = value;

        // Calculate tax if applicable
        if (taxRate > 0 && !isExcludedFromTax[from] && !isExcludedFromTax[to] && taxRecipient != address(0)) {
            taxAmount = (value * taxRate) / 10000;
            transferAmount = value - taxAmount;
        }

        balanceOf[from] -= value;
        balanceOf[to] += transferAmount;
        
        if (taxAmount > 0) {
            balanceOf[taxRecipient] += taxAmount;
            emit Transfer(from, taxRecipient, taxAmount);
        }

        emit Transfer(from, to, transferAmount);
        return true;
    }

    function mint(address to, uint256 amount) public onlyOwner {
        require(mintingEnabled, "Minting is disabled");
        require(to != address(0), "Mint to zero address");
        
        totalSupply += amount;
        balanceOf[to] += amount;
        emit Transfer(address(0), to, amount);
    }

    function burn(uint256 amount) public {
        require(burningEnabled, "Burning is disabled");
        require(balanceOf[msg.sender] >= amount, "Insufficient balance");
        
        balanceOf[msg.sender] -= amount;
        totalSupply -= amount;
        emit Transfer(msg.sender, address(0), amount);
    }

    function burnFrom(address account, uint256 amount) public {
        require(burningEnabled, "Burning is disabled");
        uint256 currentAllowance = allowance[account][msg.sender];
        require(currentAllowance >= amount, "Insufficient allowance");
        
        allowance[account][msg.sender] = currentAllowance - amount;
        balanceOf[account] -= amount;
        totalSupply -= amount;
        emit Transfer(account, address(0), amount);
    }

    function toggleMinting() public onlyOwner {
        mintingEnabled = !mintingEnabled;
        emit MintingToggled(mintingEnabled);
    }

    function toggleBurning() public onlyOwner {
        burningEnabled = !burningEnabled;
        emit BurningToggled(burningEnabled);
    }

    function setTaxRate(uint256 _taxRate) public onlyOwner {
        require(_taxRate <= 1000, "Tax rate cannot exceed 10%");
        uint256 oldRate = taxRate;
        taxRate = _taxRate;
        emit TaxRateUpdated(oldRate, _taxRate);
    }

    function setTaxRecipient(address _taxRecipient) public onlyOwner {
        require(_taxRecipient != address(0), "Tax recipient cannot be zero address");
        address oldRecipient = taxRecipient;
        taxRecipient = _taxRecipient;
        isExcludedFromTax[_taxRecipient] = true;
        emit TaxRecipientUpdated(oldRecipient, _taxRecipient);
    }

    function setTaxExclusion(address account, bool excluded) public onlyOwner {
        isExcludedFromTax[account] = excluded;
        emit TaxExclusionUpdated(account, excluded);
    }

    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0), "New owner cannot be zero address");
        address oldOwner = owner;
        owner = newOwner;
        emit OwnershipTransferred(oldOwner, newOwner);
    }
}
