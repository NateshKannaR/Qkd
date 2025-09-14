import asyncio
import websockets
import json
import logging
from typing import Dict, Set
from protocols.quantum_internet import QuantumInternetProtocol

class QuantumServer:
    """Quantum-secured communication server"""
    
    def __init__(self, node_id: str, host: str = "localhost", port: int = 8765):
        self.node_id = node_id
        self.host = host
        self.port = port
        self.quantum_protocol = QuantumInternetProtocol(node_id)
        self.connected_clients: Dict[str, websockets.WebSocketServerProtocol] = {}
        self.logger = self._setup_logger()
        
    def _setup_logger(self) -> logging.Logger:
        logger = logging.getLogger(f"QuantumServer-{self.node_id}")
        logger.setLevel(logging.INFO)
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            f'[{self.node_id}] %(asctime)s - %(levelname)s - %(message)s'
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        return logger
    
    async def handle_client(self, websocket, path):
        """Handle incoming client connections"""
        client_id = f"client_{len(self.connected_clients)}"
        self.connected_clients[client_id] = websocket
        self.logger.info(f"Client {client_id} connected")
        
        try:
            async for message in websocket:
                await self.process_message(client_id, json.loads(message))
        except websockets.exceptions.ConnectionClosed:
            self.logger.info(f"Client {client_id} disconnected")
        finally:
            if client_id in self.connected_clients:
                del self.connected_clients[client_id]
    
    async def process_message(self, client_id: str, message: Dict):
        """Process incoming quantum protocol messages"""
        msg_type = message.get('type')
        
        if msg_type == 'establish_qkd':
            target = message.get('target')
            success = await self.quantum_protocol.establish_quantum_channel(target)
            await self.send_response(client_id, {
                'type': 'qkd_result',
                'success': success,
                'target': target
            })
            
        elif msg_type == 'distribute_entanglement':
            target = message.get('target')
            n_pairs = message.get('pairs', 1000)
            success = await self.quantum_protocol.distribute_entanglement(target, n_pairs)
            await self.send_response(client_id, {
                'type': 'entanglement_result',
                'success': success,
                'target': target
            })
            
        elif msg_type == 'send_quantum_message':
            target = message.get('target')
            content = message.get('content')
            encrypted = self.quantum_protocol.quantum_encrypt(content, target)
            
            if encrypted:
                await self.send_response(client_id, {
                    'type': 'message_encrypted',
                    'target': target,
                    'encrypted_data': encrypted.hex()
                })
            else:
                await self.send_response(client_id, {
                    'type': 'encryption_failed',
                    'target': target
                })
                
        elif msg_type == 'get_status':
            status = self.quantum_protocol.get_network_status()
            await self.send_response(client_id, {
                'type': 'status',
                'data': status
            })
    
    async def send_response(self, client_id: str, response: Dict):
        """Send response to specific client"""
        if client_id in self.connected_clients:
            await self.connected_clients[client_id].send(json.dumps(response))
    
    async def broadcast_message(self, message: Dict):
        """Broadcast message to all connected clients"""
        if self.connected_clients:
            await asyncio.gather(
                *[client.send(json.dumps(message)) for client in self.connected_clients.values()],
                return_exceptions=True
            )
    
    async def start_server(self):
        """Start the quantum server"""
        self.logger.info(f"Starting quantum server on {self.host}:{self.port}")
        
        async with websockets.serve(self.handle_client, self.host, self.port):
            self.logger.info("Quantum server is running...")
            await asyncio.Future()  # Run forever
    
    async def simulate_quantum_network(self):
        """Simulate quantum network operations"""
        while True:
            # Periodic entanglement distribution
            for target in ['node_b', 'node_c']:
                if target not in self.quantum_protocol.quantum_keys:
                    await self.quantum_protocol.establish_quantum_channel(target)
                    await self.quantum_protocol.distribute_entanglement(target)
            
            await asyncio.sleep(30)  # Every 30 seconds

if __name__ == "__main__":
    import sys
    
    node_id = sys.argv[1] if len(sys.argv) > 1 else "node_a"
    port = int(sys.argv[2]) if len(sys.argv) > 2 else 8765
    
    server = QuantumServer(node_id, port=port)
    
    # Run server and network simulation concurrently
    asyncio.run(asyncio.gather(
        server.start_server(),
        server.simulate_quantum_network()
    ))