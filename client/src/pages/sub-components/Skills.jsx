
import { Card } from "@/components/ui/card";
import axios from "axios";
import React, { useEffect, useState } from "react";

const Skills = () => {
  const [skills, setSkills] = useState([]);

  useEffect(() => {
    const getMySkills = async () => {
      try {
        const { data } = await axios.get(
          "http://localhost:4000/api/v1/skill/getall",
          { withCredentials: true },
        );

        setSkills(data.skills || []);
      } catch (error) {
        console.error(
          "Skills fetching error:",
          error.response?.data || error.message,
        );
      }
    };

    getMySkills();
  }, []);

  return (
    <div className="w-full flex flex-col gap-8 sm:gap-12">

      {/* Skills Heading */}
      <div className="w-full max-w-6xl mx-auto flex items-center justify-center gap-3 sm:gap-6">
        <span className="flex-1 h-0.5 bg-slate-300"></span>

        <h1 className="text-tubeLight-effect inline-flex! w-auto! text-[2rem] sm:text-[2.75rem] md:text-[3rem] lg:text-[3.8rem] tracking-[8px] sm:tracking-[15px] dancing_text font-extrabold whitespace-nowrap">
          SKILLS
        </h1>

        <span className="flex-1 h-0.5 bg-slate-300"></span>
      </div>

      {/* Skills Grid */}
      <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5 gap-4 sm:gap-6">
        {skills.map((element) => (
          <Card
            key={element._id}
            className="min-h-36 sm:min-h-44 p-5 flex flex-col justify-center items-center gap-4 text-center bg-transparent border border-slate-800 shadow-none hover:border-slate-500 hover:-translate-y-1 transition-all duration-300"
          >
            {/* SVG Center */}
            <div className="w-full h-16 sm:h-24 flex items-center justify-center">
              <img
                src={element.svg?.url}
                alt={element.title}
                className="max-h-14 sm:max-h-20 max-w-full w-auto object-contain"
              />
            </div>

            {/* Skill Name Center */}
            <p className="text-white text-sm sm:text-base font-semibold text-center">
              {element.title}
            </p>
          </Card>
        ))}
      </div>
    </div>
  );
};

export default Skills;
