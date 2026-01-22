# app/crypto.py
from Crypto.PublicKey import RSA
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256
from pathlib import Path
from app.utlis import log

class RSAService:
    """RSA key management and signature operations"""
    
    def __init__(self, key_dir: Path = Path("keys")):
        self.key_dir = Path(key_dir)
        self.key_dir.mkdir(parents=True, exist_ok=True)
        self._key_cache = {}  # Cache for loaded keys
    
    def generate_keys(self, username: str, bits: int = 2048):
        """Generate and store RSA key pair for user"""
        key = RSA.generate(bits)
        private_key = key.export_key()
        public_key = key.publickey().export_key()
        
        priv_path = self.key_dir / f"{username}_private.pem"
        pub_path = self.key_dir / f"{username}_public.pem"
        
        priv_path.write_bytes(private_key)
        pub_path.write_bytes(public_key)
        
        # Clear cache
        self._key_cache.pop(f"{username}_private", None)
        self._key_cache.pop(f"{username}_public", None)
        
        log(f"Generated RSA keys for {username}")
    
    def ensure_keys_exist(self, username: str, bits: int = 2048):
        """Generate keys if they don't exist"""
        priv_path = self.key_dir / f"{username}_private.pem"
        pub_path = self.key_dir / f"{username}_public.pem"
        
        if not priv_path.exists() or not pub_path.exists():
            self.generate_keys(username, bits)
    
    def load_private(self, username: str):
        """Load private key with caching"""
        cache_key = f"{username}_private"
        if cache_key in self._key_cache:
            return self._key_cache[cache_key]
        
        priv_path = self.key_dir / f"{username}_private.pem"
        if not priv_path.exists():
            self.generate_keys(username)
        
        key = RSA.import_key(priv_path.read_bytes())
        self._key_cache[cache_key] = key
        return key
    
    def load_public(self, username: str):
        """Load public key with caching"""
        cache_key = f"{username}_public"
        if cache_key in self._key_cache:
            return self._key_cache[cache_key]
        
        pub_path = self.key_dir / f"{username}_public.pem"
        if not pub_path.exists():
            self.generate_keys(username)
        
        key = RSA.import_key(pub_path.read_bytes())
        self._key_cache[cache_key] = key
        return key
    
    def sign(self, message: str, private_key) -> str:
        """Sign message with private key and return hex signature"""
        h = SHA256.new(message.encode("utf-8"))
        signature = pkcs1_15.new(private_key).sign(h)
        return signature.hex()
    
    def verify(self, message: str, signature_hex: str, public_key) -> bool:
        """Verify message signature with public key"""
        try:
            h = SHA256.new(message.encode("utf-8"))
            pkcs1_15.new(public_key).verify(h, bytes.fromhex(signature_hex))
            return True
        except Exception as e:
            log(f"Signature verification failed: {e}")
            return False