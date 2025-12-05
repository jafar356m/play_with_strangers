/**
 * Turf service
 */
import api from './api';

export const turfService = {
    async getTurfs(filters = {}) {
        const params = new URLSearchParams(filters);
        const response = await api.get(`/turfs/?${params}`);
        return response.data;
    },

    async getTurfDetail(id) {
        const response = await api.get(`/turfs/${id}/`);
        return response.data;
    },

    async getAvailableSlots(turfId, date) {
        const response = await api.get(`/turfs/${turfId}/slots/?date=${date}`);
        return response.data;
    },
};
