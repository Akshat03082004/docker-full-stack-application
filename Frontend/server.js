const express = require("express");
const axios = require("axios");

const app = express();

app.set("view engine","ejs");

app.get("/",async(req,res)=>{

    try{

        const response=await axios.get("http://backend:5000");

        res.render("index",{
            users:response.data
        });

    }catch(err){

        res.render("index",{
            users:[]
        });

    }

});

app.listen(3000,()=>{

console.log("Frontend Running");

});