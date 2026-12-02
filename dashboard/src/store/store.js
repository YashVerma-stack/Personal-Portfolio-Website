import { configureStore } from "@reduxjs/toolkit";
import userReducer from "./slices/userSlice";
import forgotPasswordReducer from "./slices/forgotResetPasswordSlice";
import messageReducer from "./slices/messagesSlice";

export const store = configureStore({
    reducer: {
        user: userReducer,
        forgotPassword: forgotPasswordReducer,
        messages: messageReducer
    }
})