/**
 * Match service
 */
import api from './api';

export const matchService = {
    async getMatches(filters = {}) {
        const params = new URLSearchParams(filters);
        const response = await api.get(`/matches/?${params}`);
        return response.data;
    },

    async getMatchDetail(id) {
        const response = await api.get(`/matches/${id}/`);
        return response.data;
    },

    async createMatch(data) {
        const response = await api.post('/matches/create/', data);
        return response.data;
    },

    async joinMatch(matchId, paymentId = null) {
        const response = await api.post(`/matches/${matchId}/join/`, { payment_id: paymentId });
        return response.data;
    },

    async leaveMatch(matchId) {
        const response = await api.post(`/matches/${matchId}/leave/`);
        return response.data;
    },

    async getMyMatches(status = null) {
        const params = status ? `?status=${status}` : '';
        const response = await api.get(`/matches/my-matches/${params}`);
        return response.data;
    },

    async submitAvailability(data) {
        const response = await api.post('/matches/availability/', data);
        return response.data;
    },

    async findBestSlot(data) {
        const response = await api.post('/matches/find-best-slot/', data);
        return response.data;
    },
};
