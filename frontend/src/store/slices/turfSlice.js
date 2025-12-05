/**
 * Turf Redux slice
 */
import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import { turfService } from '../../services/turfService';

export const fetchTurfs = createAsyncThunk('turfs/fetchTurfs', async (filters) => {
    const response = await turfService.getTurfs(filters);
    return response;
});

export const fetchTurfDetail = createAsyncThunk('turfs/fetchTurfDetail', async (id) => {
    const response = await turfService.getTurfDetail(id);
    return response;
});

const turfSlice = createSlice({
    name: 'turfs',
    initialState: {
        turfs: [],
        currentTurf: null,
        loading: false,
        error: null,
    },
    reducers: {},
    extraReducers: (builder) => {
        builder
            .addCase(fetchTurfs.pending, (state) => {
                state.loading = true;
            })
            .addCase(fetchTurfs.fulfilled, (state, action) => {
                state.loading = false;
                state.turfs = action.payload;
            })
            .addCase(fetchTurfs.rejected, (state, action) => {
                state.loading = false;
                state.error = action.error.message;
            })
            .addCase(fetchTurfDetail.fulfilled, (state, action) => {
                state.currentTurf = action.payload;
            });
    },
});

export default turfSlice.reducer;
