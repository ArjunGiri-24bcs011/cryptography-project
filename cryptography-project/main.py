import tkinter as tk
from tkinter import ttk, messagebox
from aes_module import encrypt_aes, decrypt_aes
from rsa_module import generate_keys, encrypt_rsa, decrypt_rsa
from sha_module import generate_sha256
import sys

class CryptoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Cryptography Project GUI")
        self.root.geometry("750x650")

        self.tab_control = ttk.Notebook(root)
        
        self.tab_aes = ttk.Frame(self.tab_control)
        self.tab_rsa = ttk.Frame(self.tab_control)
        self.tab_sha = ttk.Frame(self.tab_control)

        self.tab_control.add(self.tab_aes, text='AES-256')
        self.tab_control.add(self.tab_rsa, text='RSA')
        self.tab_control.add(self.tab_sha, text='SHA-256')
        
        self.tab_control.pack(expand=1, fill='both')

        self.setup_aes_tab()
        self.setup_rsa_tab()
        self.setup_sha_tab()

    # --- AES Tab ---
    def setup_aes_tab(self):
        lbl_msg = tk.Label(self.tab_aes, text="Message to Encrypt:", font=("Arial", 10, "bold"))
        lbl_msg.pack(pady=(10, 0))
        self.aes_msg = tk.Text(self.tab_aes, height=4)
        self.aes_msg.pack(fill='x', padx=20, pady=5)

        lbl_key = tk.Label(self.tab_aes, text="Secret Key (will be hashed to 256-bit):", font=("Arial", 10, "bold"))
        lbl_key.pack(pady=(10, 0))
        self.aes_key = tk.Entry(self.tab_aes, show="*", font=("Arial", 12))
        self.aes_key.pack(fill='x', padx=20, pady=5)

        btn_frame = tk.Frame(self.tab_aes)
        btn_frame.pack(pady=15)
        tk.Button(btn_frame, text="Encrypt", width=15, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), command=self.do_aes_encrypt).pack(side=tk.LEFT, padx=20)
        tk.Button(btn_frame, text="Decrypt", width=15, bg="#2196F3", fg="white", font=("Arial", 10, "bold"), command=self.do_aes_decrypt).pack(side=tk.LEFT, padx=20)

        lbl_out = tk.Label(self.tab_aes, text="Ciphertext / Decrypted Message:", font=("Arial", 10, "bold"))
        lbl_out.pack(pady=(10, 0))
        self.aes_out = tk.Text(self.tab_aes, height=5)
        self.aes_out.pack(fill='x', padx=20, pady=5)
        
        lbl_iv = tk.Label(self.tab_aes, text="IV (Initialization Vector):", font=("Arial", 10, "bold"))
        lbl_iv.pack(pady=(10, 0))
        self.aes_iv = tk.Entry(self.tab_aes, font=("Courier", 10))
        self.aes_iv.pack(fill='x', padx=20, pady=5)

    def do_aes_encrypt(self):
        msg = self.aes_msg.get("1.0", tk.END).strip()
        key = self.aes_key.get().strip()
        if not msg or not key:
            messagebox.showerror("Error", "Message and Key are required for encryption.")
            return
            
        ciphertext, iv = encrypt_aes(msg, key)
        if ciphertext:
            self.aes_out.delete("1.0", tk.END)
            self.aes_out.insert(tk.END, ciphertext)
            self.aes_iv.delete(0, tk.END)
            self.aes_iv.insert(0, iv)

    def do_aes_decrypt(self):
        ctext = self.aes_out.get("1.0", tk.END).strip()
        key = self.aes_key.get().strip()
        iv = self.aes_iv.get().strip()
        
        if ctext.startswith("Decrypted: "):
            messagebox.showinfo("Wait", "Text is already decrypted!")
            return
            
        if not ctext or not key or not iv:
            messagebox.showerror("Error", "Ciphertext, Key, and IV are required for decryption.")
            return
            
        plaintext = decrypt_aes(ctext, key, iv)
        if plaintext:
            self.aes_out.delete("1.0", tk.END)
            self.aes_out.insert(tk.END, f"Decrypted: {plaintext}")
        else:
            messagebox.showerror("Error", "Decryption failed. Check key, IV, or corrupted ciphertext.")

    # --- RSA Tab ---
    def setup_rsa_tab(self):
        btn_gen = tk.Button(self.tab_rsa, text="Generate New RSA 2048 keys", bg="#FF9800", fg="white", font=("Arial", 10, "bold"), command=self.do_rsa_gen)
        btn_gen.pack(pady=15)

        keys_frame = tk.Frame(self.tab_rsa)
        keys_frame.pack(fill='x', padx=20)
        
        # Grid weight for equal expansion
        keys_frame.columnconfigure(0, weight=1)
        keys_frame.columnconfigure(1, weight=1)
        
        tk.Label(keys_frame, text="Public Key (Shareable):", font=("Arial", 9, "bold")).grid(row=0, column=0, pady=5, sticky='w')
        self.rsa_pub = tk.Text(keys_frame, height=7, font=("Courier", 8))
        self.rsa_pub.grid(row=1, column=0, padx=(0, 5), sticky='ew')
        
        tk.Label(keys_frame, text="Private Key (Secret):", font=("Arial", 9, "bold")).grid(row=0, column=1, pady=5, sticky='w')
        self.rsa_pri = tk.Text(keys_frame, height=7, font=("Courier", 8))
        self.rsa_pri.grid(row=1, column=1, padx=(5, 0), sticky='ew')

        tk.Label(self.tab_rsa, text="Message to Encrypt/Decrypt:", font=("Arial", 10, "bold")).pack(pady=(15, 0))
        self.rsa_msg = tk.Text(self.tab_rsa, height=4)
        self.rsa_msg.pack(fill='x', padx=20, pady=5)

        btn_frame = tk.Frame(self.tab_rsa)
        btn_frame.pack(pady=10)
        tk.Button(btn_frame, text="Encrypt with Public Key", bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), command=self.do_rsa_encrypt).pack(side=tk.LEFT, padx=10)
        tk.Button(btn_frame, text="Decrypt with Private Key", bg="#2196F3", fg="white", font=("Arial", 10, "bold"), command=self.do_rsa_decrypt).pack(side=tk.LEFT, padx=10)

        tk.Label(self.tab_rsa, text="Output Cylinder (Ciphertext / Plaintext):", font=("Arial", 10, "bold")).pack(pady=(10, 0))
        self.rsa_out = tk.Text(self.tab_rsa, height=6)
        self.rsa_out.pack(fill='x', padx=20, pady=5)

    def do_rsa_gen(self):
        pub, pri = generate_keys()
        if pub and pri:
            self.rsa_pub.delete("1.0", tk.END)
            self.rsa_pub.insert(tk.END, pub)
            self.rsa_pri.delete("1.0", tk.END)
            self.rsa_pri.insert(tk.END, pri)
            messagebox.showinfo("Success", "RSA Keys generated and saved to 'public_key.pem' and 'private_key.pem'.")

    def do_rsa_encrypt(self):
        msg = self.rsa_msg.get("1.0", tk.END).strip()
        pub = self.rsa_pub.get("1.0", tk.END).strip()
        if not msg or not pub:
            messagebox.showerror("Error", "Message and Public Key are required for RSA encryption.")
            return
            
        ctext = encrypt_rsa(msg, pub)
        if ctext:
            self.rsa_out.delete("1.0", tk.END)
            self.rsa_out.insert(tk.END, ctext)
            self.rsa_msg.delete("1.0", tk.END) # Clear message field naturally

    def do_rsa_decrypt(self):
        ctext = self.rsa_out.get("1.0", tk.END).strip()
        pri = self.rsa_pri.get("1.0", tk.END).strip()
        
        if ctext.startswith("Decrypted: "):
            messagebox.showinfo("Wait", "Text is already decrypted!")
            return
            
        if not ctext or not pri:
            messagebox.showerror("Error", "Ciphertext (in Output box) and Private Key are required for decryption.")
            return
            
        plaintext = decrypt_rsa(ctext, pri)
        if plaintext:
            self.rsa_out.delete("1.0", tk.END)
            self.rsa_out.insert(tk.END, f"Decrypted: {plaintext}")
        else:
            messagebox.showerror("Error", "RSA Decryption failed.")

    # --- SHA-256 Tab ---
    def setup_sha_tab(self):
        lbl_desc = tk.Label(self.tab_sha, text="SHA-256 is an irreversible hashing algorithm.", font=("Arial", 10, "italic"))
        lbl_desc.pack(pady=15)
        
        tk.Label(self.tab_sha, text="Input Text / Password:", font=("Arial", 10, "bold")).pack(pady=5)
        self.sha_in = tk.Text(self.tab_sha, height=5)
        self.sha_in.pack(fill='x', padx=30)

        tk.Button(self.tab_sha, text="Generate SHA-256 Hash", bg="#f44336", fg="white", font=("Arial", 11, "bold"), pady=5, command=self.do_sha).pack(pady=20)

        tk.Label(self.tab_sha, text="Hexadecimal Hash Output:", font=("Arial", 10, "bold")).pack(pady=5)
        self.sha_out = tk.Entry(self.tab_sha, font=("Courier", 12))
        self.sha_out.pack(fill='x', padx=30, pady=5)

    def do_sha(self):
        text = self.sha_in.get("1.0", tk.END).strip()
        if not text:
            messagebox.showerror("Error", "Please enter some text to hash.")
            return
            
        h = generate_sha256(text)
        if h:
            self.sha_out.delete(0, tk.END)
            self.sha_out.insert(0, h)

def main():
    # If a terminal runs this, the event loop will take over
    root = tk.Tk()
    app = CryptoApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
