import { configureStore } from "@reduxjs/toolkit";
import userReducer from "./slices/userSlice";
import forgotPasswordReducer from "./slices/forgotResetPasswordSlice";
import messageReducer from "./slices/messagesSlice";
import timelineReducer from './slices/timelineSlice';
import skillReducer from './slices/skillSlice';

export const store = configureStore({
    reducer: {
        user: userReducer,
        forgotPassword: forgotPasswordReducer,
        messages: messageReducer,
        timeline: timelineReducer,
        skill: skillReducer,
    },
})