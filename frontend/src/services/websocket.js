/**
 * WebSocket client for real-time match lobby
 */
import { io } from 'socket.io-client';

const WS_BASE_URL = import.meta.env.VITE_WS_URL || 'ws://localhost:8000';

class WebSocketService {
    constructor() {
        this.socket = null;
        this.matchId = null;
    }

    connect(matchId) {
        if (this.socket && this.socket.connected) {
            this.disconnect();
        }

        this.matchId = matchId;
        const token = localStorage.getItem('access_token');

        this.socket = new WebSocket(`${WS_BASE_URL}/ws/match/${matchId}/?token=${token}`);

        this.socket.onopen = () => {
            console.log('WebSocket connected');
        };

        this.socket.onerror = (error) => {
            console.error('WebSocket error:', error);
        };

        this.socket.onclose = () => {
            console.log('WebSocket disconnected');
        };

        return this.socket;
    }

    disconnect() {
        if (this.socket) {
            this.socket.close();
            this.socket = null;
        }
    }

    sendMessage(message) {
        if (this.socket && this.socket.readyState === WebSocket.OPEN) {
            this.socket.send(JSON.stringify({
                type: 'chat_message',
                message,
            }));
        }
    }

    onMessage(callback) {
        if (this.socket) {
            this.socket.onmessage = (event) => {
                const data = JSON.parse(event.data);
                callback(data);
            };
        }
    }
}

export default new WebSocketService();
