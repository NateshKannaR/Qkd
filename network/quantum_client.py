import asyncio
import websockets
import json
import sys
from typing import Optional

class QuantumClient:
    """Client for quantum-secured communication"""
    
    def __init__(self, client_id: str):
        self.client_id = client_id
        self.websocket: Optional[websockets.WebSocketClientProtocol] = None
        
    async def connect(self, host: str = "localhost", port: int = 8765):
        """Connect to quantum server"""
        uri = f"ws://{host}:{port}"
        print(f"[{self.client_id}] Connecting to {uri}")
        
        try:
            self.websocket = await websockets.connect(uri)
            print(f"[{self.client_id}] Connected successfully")
            return True
        except Exception as e:
            print(f"[{self.client_id}] Connection failed: {e}")
            return False
    
    async def send_message(self, message: dict):
        """Send message to quantum server"""
        if self.websocket:
            await self.websocket.send(json.dumps(message))
    
    async def receive_message(self):
        """Receive message from quantum server"""
        if self.websocket:
            response = await self.websocket.recv()
            return json.loads(response)
        return None
    
    async def establish_qkd(self, target_node: str):
        """Request QKD establishment with target node"""
        await self.send_message({
            'type': 'establish_qkd',
            'target': target_node
        })
        
        response = await self.receive_message()
        if response and response.get('type') == 'qkd_result':
            success = response.get('success')
            print(f"[{self.client_id}] QKD with {target_node}: {'SUCCESS' if success else 'FAILED'}")
            return success
        return False
    
    async def distribute_entanglement(self, target_node: str, pairs: int = 1000):
        """Request entanglement distribution"""
        await self.send_message({
            'type': 'distribute_entanglement',
            'target': target_node,
            'pairs': pairs
        })
        
        response = await self.receive_message()
        if response and response.get('type') == 'entanglement_result':
            success = response.get('success')
            print(f"[{self.client_id}] Entanglement with {target_node}: {'SUCCESS' if success else 'FAILED'}")
            return success
        return False
    
    async def send_quantum_message(self, target_node: str, content: str):
        """Send quantum-encrypted message"""
        await self.send_message({
            'type': 'send_quantum_message',
            'target': target_node,
            'content': content
        })
        
        response = await self.receive_message()
        if response:
            if response.get('type') == 'message_encrypted':
                encrypted_data = response.get('encrypted_data')
                print(f"[{self.client_id}] Message encrypted for {target_node}")
                print(f"Encrypted data: {encrypted_data[:50]}...")
                return True
            elif response.get('type') == 'encryption_failed':
                print(f"[{self.client_id}] Encryption failed for {target_node}")
        return False
    
    async def get_status(self):
        """Get quantum network status"""
        await self.send_message({'type': 'get_status'})
        
        response = await self.receive_message()
        if response and response.get('type') == 'status':
            status = response.get('data')
            print(f"[{self.client_id}] Network Status:")
            print(f"  Node ID: {status.get('node_id')}")
            print(f"  Quantum Keys: {status.get('quantum_keys')}")
            print(f"  Active Connections: {status.get('active_connections')}")
            return status
        return None
    
    async def interactive_session(self):
        """Interactive client session"""
        print(f"\n[{self.client_id}] Quantum Client Interactive Session")
        print("Commands: qkd <target>, entangle <target>, send <target> <message>, status, quit")
        
        while True:
            try:
                command = input(f"[{self.client_id}]> ").strip().split()
                
                if not command:
                    continue
                    
                if command[0] == 'quit':
                    break
                elif command[0] == 'qkd' and len(command) > 1:
                    await self.establish_qkd(command[1])
                elif command[0] == 'entangle' and len(command) > 1:
                    await self.distribute_entanglement(command[1])
                elif command[0] == 'send' and len(command) > 2:
                    target = command[1]
                    message = ' '.join(command[2:])
                    await self.send_quantum_message(target, message)
                elif command[0] == 'status':
                    await self.get_status()
                else:
                    print("Invalid command")
                    
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"Error: {e}")
    
    async def disconnect(self):
        """Disconnect from server"""
        if self.websocket:
            await self.websocket.close()
            print(f"[{self.client_id}] Disconnected")

async def main():
    client_id = sys.argv[1] if len(sys.argv) > 1 else "client_1"
    host = sys.argv[2] if len(sys.argv) > 2 else "localhost"
    port = int(sys.argv[3]) if len(sys.argv) > 3 else 8765
    
    client = QuantumClient(client_id)
    
    if await client.connect(host, port):
        await client.interactive_session()
    
    await client.disconnect()

if __name__ == "__main__":
    asyncio.run(main())