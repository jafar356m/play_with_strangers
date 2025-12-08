/**
 * Auth Redux slice
 */
import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import { authService } from '../../services/authService';

export const getProfile = createAsyncThunk('auth/getProfile', async () => {
    const response = await authService.getProfile();
    return response;
});

export const login = createAsyncThunk('auth/login', async (credentials, { dispatch, rejectWithValue }) => {
    try {
        const response = await authService.login(credentials);
        dispatch(getProfile());
        return response;
    } catch (error) {
        if (error.response && error.response.data) {
            const errorData = error.response.data;
            return rejectWithValue(errorData.error || errorData.detail || 'Login failed. Please check your credentials.');
        }
        return rejectWithValue(error.message || 'Login failed. Please try again.');
    }
});

export const register = createAsyncThunk('auth/register', async (userData, { dispatch, rejectWithValue }) => {
    try {
        const response = await authService.register(userData);
        dispatch(getProfile());
        return response;
    } catch (error) {
        // Extract detailed error message from the response
        if (error.response && error.response.data) {
            // Handle different error formats from the backend
            const errorData = error.response.data;

            // If there are field-specific errors (e.g., {username: ["..."], email: ["..."]})
            if (typeof errorData === 'object' && !errorData.error && !errorData.detail) {
                const errorMessages = Object.entries(errorData)
                    .map(([field, messages]) => {
                        const fieldName = field.charAt(0).toUpperCase() + field.slice(1).replace('_', ' ');
                        return `${fieldName}: ${Array.isArray(messages) ? messages.join(', ') : messages}`;
                    })
                    .join('. ');
                return rejectWithValue(errorMessages);
            }

            // If there's a general error or detail message
            return rejectWithValue(errorData.error || errorData.detail || 'Registration failed. Please try again.');
        }

        // Fallback to generic message
        return rejectWithValue(error.message || 'Registration failed. Please try again.');
    }
});

export const logout = createAsyncThunk('auth/logout', async () => {
    await authService.logout();
});

const authSlice = createSlice({
    name: 'auth',
    initialState: {
        user: null,
        isAuthenticated: authService.isAuthenticated(),
        loading: false,
        error: null,
    },
    reducers: {
        clearError: (state) => {
            state.error = null;
        },
    },
    extraReducers: (builder) => {
        builder
            // Login
            .addCase(login.pending, (state) => {
                state.loading = true;
                state.error = null;
            })
            .addCase(login.fulfilled, (state, action) => {
                state.loading = false;
                state.isAuthenticated = true;
                state.user = action.payload.user;
            })
            .addCase(login.rejected, (state, action) => {
                state.loading = false;
                state.error = action.payload || action.error.message;
            })
            // Register
            .addCase(register.pending, (state) => {
                state.loading = true;
                state.error = null;
            })
            .addCase(register.fulfilled, (state, action) => {
                state.loading = false;
                state.isAuthenticated = true;
                state.user = action.payload.user;
            })
            .addCase(register.rejected, (state, action) => {
                state.loading = false;
                state.error = action.payload || action.error.message;
            })
            // Get Profile
            .addCase(getProfile.fulfilled, (state, action) => {
                state.user = action.payload;
            })
            // Logout
            .addCase(logout.fulfilled, (state) => {
                state.user = null;
                state.isAuthenticated = false;
            });
    },
});

export const { clearError } = authSlice.actions;
export default authSlice.reducer;
