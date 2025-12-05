/**
 * Redux store configuration
 */
import { configureStore } from '@reduxjs/toolkit';
import authReducer from './slices/authSlice';
import turfReducer from './slices/turfSlice';
import matchReducer from './slices/matchSlice';
import notificationReducer from './slices/notificationSlice';

export const store = configureStore({
    reducer: {
        auth: authReducer,
        turfs: turfReducer,
        matches: matchReducer,
        notifications: notificationReducer,
    },
});
